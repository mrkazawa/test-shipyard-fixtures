// Shipyard fixture: NestJS (TypeScript): built with tsc, started with `npm start`.
import "reflect-metadata";
import { Controller, Get, Header, InternalServerErrorException, Module } from "@nestjs/common";
import { NestFactory } from "@nestjs/core";
import { broken, crashIfAsked, greeting } from "./contract";

@Controller()
class AppController {
  @Get()
  home(): string {
    if (broken()) throw new InternalServerErrorException("greeting.txt starts with ERROR500");
    return `NestJS on Shipyard: ${greeting()}`;
  }

  @Get("greeting")
  @Header("Content-Type", "text/plain")
  showGreeting(): string {
    return greeting();
  }
}

@Module({ controllers: [AppController] })
class AppModule {}

async function main(): Promise<void> {
  crashIfAsked();
  const app = await NestFactory.create(AppModule);
  await app.listen(Number(process.env.PORT) || 3000, "0.0.0.0");
}

void main();
