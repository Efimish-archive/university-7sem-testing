// Единый формат ошибок API (НТ-11): { status, message } + корректный HTTP-статус.

import { StatusMap, InvertedStatusMap } from "elysia";

type HttpStatusNumber = 400 | 401 | 404 | 409;
type HttpStatusString = InvertedStatusMap[HttpStatusNumber];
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

  toJSON() {
    return { status: this.status, message: this.message };
  }
}

export const badRequest = (message: string) => new HttpError(400, message);

export const unauthorized = (message = "Требуется аутентификация.") =>
  new HttpError(401, message);

export const notFound = (message = "Ресурс не найден.") =>
  new HttpError(404, message);

export const conflict = (message: string) => new HttpError(409, message);
