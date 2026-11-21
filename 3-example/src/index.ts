import { Elysia } from "elysia";
import { node } from "@elysiajs/node";
import { cors } from "@elysia/cors";
import { openapi } from "@elysia/openapi";
import { z } from "zod";
import { HttpError } from "@/error";
import { authController } from "@/controllers/auth.controller";
// import { subscriptionsController } from "@/users/users.controller";
import { env } from "@/env";

new Elysia({ adapter: node() })
  .use(
    openapi({
      path: "",
      documentation: {
        info: {
          title: "Подписки API",
          version: "0.0.0",
        },
        components: {
          securitySchemes: {
            bearer: {
              type: "http",
              scheme: "bearer",
              bearerFormat: "JWT",
            },
          },
        },
      },
      mapJsonSchema: {
        zod: z.toJSONSchema,
      },
    }),
  )
  .use(cors())
  .error({ HttpError })
  .onError(({ code, error, status }) => {
    if (code === "HttpError") return status(error.status, error.toJSON());
    // other errors here
  })
  .get("/health", () => ({ status: "ok" as const }), {
    detail: {
      summary: "Проверка работоспособности",
    },
    response: {
      200: z.object({ status: z.literal("ok") }),
    },
  })
  .use(authController)
  // .use(subscriptionsController)
  .listen(env.PORT);

console.log(`Listening on http://127.0.0.1:${env.PORT}`);
