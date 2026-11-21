import { Elysia } from "elysia";
import type { AuthService } from "../services/auth-service";
import {
  loginBodySchema,
  registerBodySchema,
  toUserResponse,
  updateProfileBodySchema,
} from "../models/user.model";
import { authGuard, createJwtPlugin } from "./auth-guard";
import { rateLimit } from "./rate-limit";

export interface AuthRoutesDeps {
  authService: AuthService;
  jwtSecret: string;
  /** НТ-12: лимит запросов на /auth/* с одного IP. */
  rateLimit: { max: number; duration: number };
}

export function authRoutes({ authService, jwtSecret, rateLimit: limit }: AuthRoutesDeps) {
  return new Elysia({ prefix: "/auth" })
    .use(createJwtPlugin(jwtSecret))
    .use(rateLimit(limit))
    .post(
      "/register",
      async ({ body, jwt, set }) => {
        const user = await authService.register(body);
        set.status = 201;
        return { user: toUserResponse(user), token: await jwt.sign({ sub: String(user.id) }) };
      },
      {
        body: registerBodySchema,
        detail: { summary: "Регистрация (ФТ-1…ФТ-3)" },
      },
    )
    .post(
      "/login",
      async ({ body, jwt }) => {
        const user = await authService.login(body.username, body.password);
        return { token: await jwt.sign({ sub: String(user.id) }) };
      },
      {
        body: loginBodySchema,
        detail: { summary: "Вход, возврат JWT (ФТ-4, ФТ-5)" },
      },
    )
    .guard({}, (guarded) =>
      guarded
        .use(authGuard(jwtSecret))
        .get(
          "/me",
          async ({ userId }) => toUserResponse(await authService.getProfile(userId)),
          { detail: { summary: "Профиль текущего пользователя (ФТ-6)" } },
        )
        .patch(
          "/me",
          async ({ userId, body }) =>
            toUserResponse(await authService.updateProfile(userId, body)),
          {
            body: updateProfileBodySchema,
            detail: { summary: "Обновление профиля (ФТ-7)" },
          },
        )
        .delete(
          "/me",
          async ({ userId }) => {
            await authService.deleteAccount(userId);
            return new Response(null, { status: 204 });
          },
          { detail: { summary: "Удаление аккаунта вместе с подписками (ФТ-8)" } },
        ),
    );
}
