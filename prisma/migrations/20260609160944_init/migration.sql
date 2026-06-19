-- CreateTable
CREATE TABLE "Team" (
    "id" TEXT NOT NULL,
    "vlrId" INTEGER NOT NULL,
    "name" TEXT NOT NULL,
    "region" TEXT,
    "value" INTEGER NOT NULL DEFAULT 0,

    CONSTRAINT "Team_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "Player" (
    "id" TEXT NOT NULL,
    "vlrId" INTEGER NOT NULL,
    "name" TEXT NOT NULL,
    "nationality" TEXT,
    "role" TEXT,
    "rating" DOUBLE PRECISION,
    "acs" DOUBLE PRECISION,
    "kd" DOUBLE PRECISION,
    "transferValue" INTEGER NOT NULL DEFAULT 0,
    "teamId" TEXT,

    CONSTRAINT "Player_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE UNIQUE INDEX "Team_vlrId_key" ON "Team"("vlrId");

-- CreateIndex
CREATE UNIQUE INDEX "Player_vlrId_key" ON "Player"("vlrId");

-- AddForeignKey
ALTER TABLE "Player" ADD CONSTRAINT "Player_teamId_fkey" FOREIGN KEY ("teamId") REFERENCES "Team"("id") ON DELETE SET NULL ON UPDATE CASCADE;
