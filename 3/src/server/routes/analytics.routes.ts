import { Elysia } from "elysia";
import type { AnalyticsService } from "../services/analytics-service";
import { authGuard } from "./auth-guard";

export interface AnalyticsRoutesDeps {
  analyticsService: AnalyticsService;
  jwtSecret: string;
}

export function analyticsRoutes({ analyticsService, jwtSecret }: AnalyticsRoutesDeps) {
  return new Elysia({ prefix: "/analytics" })
    .use(authGuard(jwtSecret))
    .get("/summary", async ({ userId }) => analyticsService.summary(userId), {
      detail: { summary: "Сводка расходов по активным подпискам (ФТ-15…ФТ-17)" },
    });
}
