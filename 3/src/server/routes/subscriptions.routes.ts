import { Elysia } from "elysia";
import type { SubscriptionService } from "../services/subscription-service";
import {
  createSubscriptionBodySchema,
  idParamsSchema,
  listSubscriptionsQuerySchema,
  toSubscriptionResponse,
  upcomingQuerySchema,
  updateSubscriptionBodySchema,
} from "../models/subscription.model";
import { authGuard } from "./auth-guard";

export interface SubscriptionRoutesDeps {
  subscriptionService: SubscriptionService;
  jwtSecret: string;
}

export function subscriptionRoutes({ subscriptionService, jwtSecret }: SubscriptionRoutesDeps) {
  return (
    new Elysia({ prefix: "/subscriptions" })
      .use(authGuard(jwtSecret))
      .post(
        "",
        async ({ userId, body, set }) => {
          set.status = 201;
          return toSubscriptionResponse(await subscriptionService.create(userId, body));
        },
        { body: createSubscriptionBodySchema, detail: { summary: "Создать подписку (ФТ-9)" } },
      )
      .get(
        "",
        async ({ userId, query }) => {
          const subs = await subscriptionService.list(userId, {
            category: query.category,
            isActive: query.isActive === undefined ? undefined : query.isActive === "true",
          });
          return subs.map(toSubscriptionResponse);
        },
        {
          query: listSubscriptionsQuerySchema,
          detail: { summary: "Список подписок с фильтрами (ФТ-10)" },
        },
      )
      // ФТ-14: маршрут объявлен до /:id, чтобы "upcoming" не воспринимался как id.
      .get(
        "/upcoming",
        async ({ userId, query }) => {
          const subs = await subscriptionService.upcoming(userId, query.days);
          return subs.map(toSubscriptionResponse);
        },
        {
          query: upcomingQuerySchema,
          detail: { summary: "Ближайшие списания (ФТ-14)" },
        },
      )
      .get(
        "/:id",
        async ({ userId, params }) =>
          toSubscriptionResponse(await subscriptionService.getById(userId, params.id)),
        { params: idParamsSchema, detail: { summary: "Получить подписку (ФТ-11)" } },
      )
      .patch(
        "/:id",
        async ({ userId, params, body }) =>
          toSubscriptionResponse(await subscriptionService.update(userId, params.id, body)),
        { params: idParamsSchema, body: updateSubscriptionBodySchema, detail: { summary: "Обновить подписку (ФТ-12)" } },
      )
      .delete(
        "/:id",
        async ({ userId, params }) => {
          await subscriptionService.remove(userId, params.id);
          return new Response(null, { status: 204 });
        },
        { params: idParamsSchema, detail: { summary: "Удалить подписку (ФТ-13)" } },
      )
  );
}
