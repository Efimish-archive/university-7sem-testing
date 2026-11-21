// Сборка HTTP-приложения: ElysiaJS + официальные плагины
// (@elysiajs/jwt, @elysiajs/openapi, @elysiajs/cors) + zod-схемы.
// Документация OpenAPI — /docs (НТ-5).

import { Elysia } from "elysia";
import { cors } from "@elysiajs/cors";
import { openapi } from "@elysiajs/openapi";
import { z } from "zod";
import type { Db } from "./db";
import { HttpError } from "./errors";
import { AuthService } from "./services/auth-service";
import { SubscriptionService } from "./services/subscription-service";
import { AnalyticsService } from "./services/analytics-service";
import { authRoutes } from "./routes/auth.routes";
import { subscriptionRoutes } from "./routes/subscriptions.routes";
import { analyticsRoutes } from "./routes/analytics.routes";
import { env } from "@/env";

export interface AppDeps {
  db: Db;
  jwtSecret?: string;
  /** Часы инжектируются, чтобы логика дат (ФТ-14) тестировалась детерминированно. */
  now?: () => Date;
  /** НТ-12: rate limiting на /auth/*; по умолчанию 20 запросов в минуту с IP. */
  rateLimit?: { max: number; duration: number };
  /** Адаптер рантайма (node() из @elysiajs/node для listen). */
  adapter?: ConstructorParameters<typeof Elysia>[0] extends infer O
    ? O extends { adapter?: infer A }
      ? A
      : never
    : never;
}

function validationDetails(error: unknown): unknown {
  const message = (error as { message?: string })?.message ?? "";
  const jsonStart = message.indexOf("[");
  if (jsonStart >= 0) {
    try {
      return JSON.parse(message.slice(jsonStart));
    } catch {
      // не JSON — отдаём как текст ниже
    }
  }
  return message || undefined;
}

export function createApp(deps: AppDeps) {
  const jwtSecret =
    deps.jwtSecret ?? env.JWT_SECRET ?? "dev-secret-change-me";
  const now = deps.now ?? (() => new Date());

  const authService = new AuthService(deps.db);
  const subscriptionService = new SubscriptionService(deps.db, now);
  const analyticsService = new AnalyticsService(deps.db);

  return (
    new Elysia(deps.adapter ? { adapter: deps.adapter } : undefined)
      .use(cors())
      .use(
        openapi({
          path: "/docs",
          mapJsonSchema: { zod: z.toJSONSchema },
          documentation: {
            info: {
              title: "Subscription Manager API",
              version: "1.0.0",
              description:
                "API управления подписками: регистрация/авторизация (JWT), CRUD подписок, аналитика расходов.",
            },
            components: {
              securitySchemes: {
                bearer: { type: "http", scheme: "bearer", bearerFormat: "JWT" },
              },
            },
          },
        }),
      )
      // НТ-13: заголовки безопасности (маленький inline-вариант без лишних зависимостей).
      .onAfterHandle(({ request, set }) => {
        set.headers["x-content-type-options"] = "nosniff";
        set.headers["x-frame-options"] = "DENY";
        set.headers["referrer-policy"] = "no-referrer";
        // CSP не выставляем на /docs, чтобы не ломать Swagger UI.
        if (!new URL(request.url).pathname.startsWith("/docs")) {
          set.headers["content-security-policy"] = "default-src 'none'";
        }
      })
      // НТ-11: единый формат ошибок { status, message }, без стектрейсов и деталей БД.
      .error({ HttpError })
      .onError(({ code, error, status }) => {
        if (code === "HttpError") {
          return status(error.status, error.toJSON());
        }
        if (code === "VALIDATION" || code === "PARSE") {
          const details = validationDetails(error);
          return status(400, {
            status: 400,
            message: "Ошибка валидации входных данных.",
            ...(details !== undefined ? { details } : {}),
          });
        }
        if (code === "NOT_FOUND") {
          return status(404, {
            status: 404,
            message: "Маршрут не найден.",
          });
        }
        return status(500, {
          status: 500,
          message: "Внутренняя ошибка сервера.",
        });
      })
      // НТ-16: health-check.
      .get("/health", () => ({ status: "ok" as const }), {
        detail: { summary: "Проверка работоспособности (НТ-16)" },
      })
      .use(
        authRoutes({
          authService,
          jwtSecret,
          rateLimit: deps.rateLimit ?? { max: 20, duration: 60_000 },
        }),
      )
      .use(subscriptionRoutes({ subscriptionService, jwtSecret }))
      .use(analyticsRoutes({ analyticsService, jwtSecret }))
  );
}

export type App = ReturnType<typeof createApp>;
