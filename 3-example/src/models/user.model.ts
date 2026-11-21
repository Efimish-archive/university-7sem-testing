import { z } from "zod";
import { schema } from "@/db";
import argon2 from "argon2";

export type DbUserInsert = typeof schema.users.$inferInsert;
export type DbUserSelect = typeof schema.users.$inferSelect;

export const ApiUserInsertSchema = z.object({
  username: z.string().meta({
    description: "Логин пользователя",
  }),
  password: z.string().meta({
    description: "Пароль пользователя",
  }),
  name: z.string().meta({
    description: "Имя пользователя",
  }),
  // createdAt: ...
});

export const ApiUserSelectSchema = ApiUserInsertSchema.omit({
  password: true,
}).extend({
  id: z.int().meta({
    description: "ID пользователя",
  }),
});

export type ApiUserInsert = z.infer<typeof ApiUserInsertSchema>;
export type ApiUserSelect = z.infer<typeof ApiUserSelectSchema>;

export const apiToDb = async (data: ApiUserInsert): Promise<DbUserInsert> => ({
  username: data.username,
  passwordHash: await argon2.hash(data.password),
  name: data.name,
  // createdAt
});

export const dbToApi = (data: DbUserSelect): ApiUserSelect => ({
  id: data.id,
  username: data.username,
  name: data.username,
  // createdAt
});
