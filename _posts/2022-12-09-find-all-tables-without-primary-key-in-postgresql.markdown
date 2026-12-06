---
layout: post
title:  "Find all tables without primary key in PostgreSQL"
subtitle: >
  Audit the tables in a PostgreSQL database for a declared primary key, then
  narrow the search to one schema if needed.
description: "Use PostgreSQL’s catalog views to find tables without a primary key in the current database."
date:   2022-12-09 06:05:45
categories:
- programming
tags:
- postgresql
- database
- linux
comments: true
---

A **primary key** is the column or set of columns declared to identify each row uniquely. Finding tables without one is a useful schema audit: those tables may need a stable row identity for updates or integrations. The list alone does not establish a performance problem, and some tables deliberately use a different design.

## Search schemas in the current database

This query looks across the schemas, or named groups of tables, in the database you are connected to. It only reports objects visible to your account.

```sql
SELECT
	t.table_name
FROM information_schema.tables as t
LEFT JOIN information_schema.table_constraints as tc 
ON (
        t.table_schema = tc.table_schema
    AND t.table_name = tc.table_name 
    AND tc.constraint_type = 'PRIMARY KEY'
)
WHERE 
	t.table_type = 'BASE TABLE'
AND t.table_schema not in ('pg_catalog', 'information_schema')
AND tc.constraint_name is NULL
```

The two views under `information_schema` expose table names and declared rules, called constraints. The `LEFT JOIN` keeps each table even if no matching primary-key declaration exists. The filter keeps physical tables rather than views, excludes the named system schemas, and retains only rows with no matching constraint. Check the schema as well as the table name if the same name is used more than once.

## Restrict the search to one schema

In the second query, replace the placeholder string with the schema name, not a database name.

```sql
SELECT
	t.table_name
FROM information_schema.tables as t
LEFT JOIN information_schema.table_constraints as tc 
ON (
        t.table_schema = tc.table_schema
    AND t.table_name = tc.table_name 
    AND tc.constraint_type = 'PRIMARY KEY'
)
WHERE 
	t.table_type = 'BASE TABLE'
AND t.table_schema not in ('pg_catalog', 'information_schema')
AND t.table_schema = '<database name>' -- put database name here
AND tc.constraint_name is NULL
```

If your policy requires a primary key on every table, an empty result is what you want. Otherwise, check each result against the table’s intended role before changing it. 

Happy querying!


