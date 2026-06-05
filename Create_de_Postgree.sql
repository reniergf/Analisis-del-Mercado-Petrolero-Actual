-- Table: Corporations.BP

-- DROP TABLE IF EXISTS "Corporations"."BP";

CREATE TABLE IF NOT EXISTS "Corporations"."BP"
(
    "Date" date,
    "Close" numeric,
    "High" numeric,
    "Low" numeric,
    "Open" numeric,
    "Volume" numeric
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS "Corporations"."BP"
    OWNER to postgres;