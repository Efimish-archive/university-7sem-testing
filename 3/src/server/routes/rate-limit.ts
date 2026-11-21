import { Elysia } from "elysia";

export interface RateLimitOptions {
  /** Максимум запросов за окно. */
  max: number;
  /** Длительность окна, мс. */
  duration: number;
}

/**
 * НТ-12: простой лимитер запросов по IP (скользящее окно, in-memory).
 * Пакет elysia-rate-limit несовместим с Elysia 1.4 (старая сигнатура хуков),
 * поэтому лимитер реализован inline — это ~20 строк без внешних зависимостей.
 */
export function rateLimit({ max, duration }: RateLimitOptions) {
  const hits = new Map<string, number[]>();
  return new Elysia({ name: "rateLimit" }).onBeforeHandle(
    { as: "scoped" },
    ({ request, set }) => {
      const ip =
        request.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ?? "unknown";
      const now = Date.now();
      const windowStart = now - duration;
      const timestamps = (hits.get(ip) ?? []).filter((t) => t > windowStart);
      if (timestamps.length >= max) {
        set.status = 429;
        return {
          status: 429,
          message: "Слишком много запросов, повторите позже.",
        };
      }
      timestamps.push(now);
      hits.set(ip, timestamps);
    },
  );
}
