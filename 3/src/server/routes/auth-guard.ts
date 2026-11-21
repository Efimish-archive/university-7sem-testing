import { Elysia } from "elysia";
import { jwt } from "@elysiajs/jwt";
import { unauthorized } from "../errors";

/** НТ-8/НТ-9: JWT через @elysiajs/jwt, секрет из env, срок жизни 24 часа. */
export const createJwtPlugin = (secret: string) =>
  jwt({ name: "jwt", secret, exp: "24h" });

/**
 * Защита маршрутов: извлекает userId из Bearer-токена.
 * Все маршруты вне /auth/* и /health требуют валидный JWT (НТ-5/НТ-9).
 */
export const authGuard = (secret: string) =>
  new Elysia({ name: "authGuard" })
    .use(createJwtPlugin(secret))
    .derive({ as: "scoped" }, async ({ jwt, request }) => {
      const header = request.headers.get("authorization");
      const token = header?.startsWith("Bearer ") ? header.slice(7) : undefined;
      const payload = token ? await jwt.verify(token) : false;
      const userId = payload ? Number(payload.sub) : NaN;
      if (!payload || !Number.isInteger(userId)) {
        throw unauthorized("Отсутствует или недействителен токен доступа.");
      }
      return { userId };
    });
