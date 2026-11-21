import { StatusMap, InvertedStatusMap } from "elysia";
import { z } from "zod";

type HttpStatusNumber = StatusMap[keyof StatusMap];
type HttpStatusString = keyof StatusMap;
type HttpStatus = HttpStatusNumber | HttpStatusString;

export class HttpError extends Error {
  public readonly status: HttpStatusNumber;

  constructor(status: HttpStatus, message?: string) {
    if (typeof status !== "number") status = StatusMap[status];
    if (!message) message = InvertedStatusMap[status];

    super(message);
    this.name = "HttpError";
    this.status = status;
  }

  toJSON = () => ({
    status: this.status,
    message: this.message,
  });
}

export const HttpErrorSchema = z
  .object({
    status: z.enum(StatusMap).meta({
      description: "Код состояния HTTP",
    }),
    message: z.string().meta({
      description: "Описание ошибки",
    }),
  })
  .meta({ description: "Ошибка" });
