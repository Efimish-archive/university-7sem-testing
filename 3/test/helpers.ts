import { createApp, type App, type AppDeps } from "../src/server/app";
import { createDb, migrateDb, type Db } from "../src/server/db";

export async function createTestDb(): Promise<Db> {
  const db = createDb(":memory:");
  await migrateDb(db);
  return db;
}

export async function createTestApp(
  overrides: Partial<AppDeps> = {},
): Promise<{ app: App; db: Db }> {
  const db = await createTestDb();
  const app = createApp({
    db,
    jwtSecret: "test-secret",
    rateLimit: { max: 10_000, duration: 60_000 },
    ...overrides,
  });
  return { app, db };
}

export interface ApiResult {
  status: number;
  body: any;
  headers: Headers;
}

export async function api(
  app: App,
  method: string,
  path: string,
  opts: { body?: unknown; token?: string; rawBody?: string } = {},
): Promise<ApiResult> {
  const res = await app.handle(
    new Request(`http://localhost${path}`, {
      method,
      headers: {
        ...(opts.body !== undefined || opts.rawBody !== undefined
          ? { "content-type": "application/json" }
          : {}),
        ...(opts.token ? { authorization: `Bearer ${opts.token}` } : {}),
      },
      body:
        opts.rawBody ?? (opts.body !== undefined ? JSON.stringify(opts.body) : undefined),
    }),
  );
  const text = await res.text();
  let body: any = null;
  try {
    body = JSON.parse(text);
  } catch {
    // пустое тело (204) — оставляем null
  }
  return { status: res.status, body, headers: res.headers };
}

export const VALID_SUBSCRIPTION = {
  name: "Netflix",
  amount: 799,
  billingCycle: "monthly" as const,
  nextBillingDate: "2026-06-15",
  category: "entertainment",
};

export async function registerUser(
  app: App,
  username = "user1",
  password = "secret123",
): Promise<{ token: string; userId: number }> {
  const res = await api(app, "POST", "/auth/register", { body: { username, password } });
  if (res.status !== 201) throw new Error(`register failed: ${JSON.stringify(res.body)}`);
  return { token: res.body.token, userId: res.body.user.id };
}
