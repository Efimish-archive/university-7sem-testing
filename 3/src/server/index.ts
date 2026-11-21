// Точка входа: применение миграций и запуск HTTP-сервера на Node.js
// через официальный адаптер @elysiajs/node.

import { node } from "@elysiajs/node";
import { createApp } from "./app";
import { createDb, migrateDb } from "./db";
import { env } from "./env";

const db = createDb(env.DATABASE_URL);
await migrateDb(db);

createApp({ db, jwtSecret: env.JWT_SECRET, adapter: node() }).listen(env.PORT);

console.log(`Subscription Manager API listening on http://localhost:${env.PORT}`);
console.log(`OpenAPI docs: http://localhost:${env.PORT}/docs`);
