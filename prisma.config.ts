import { defineConfig } from 'prisma/config';

export default defineConfig({
  schema: './prisma/schema.prisma',
  datasource: {
    // Hardcode the DIRECT URL here (without -pooler)
    url: "postgresql://neondb_owner:npg_HU8gznEvSTw7@ep-rough-lab-aqsh0iia.c-8.us-east-1.aws.neon.tech/neondb?sslmode=require",
  },
});