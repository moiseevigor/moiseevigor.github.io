---
layout: post
title:  "Find all tables without primary key in MySQL"
description: "Query that helps to find tables without primary key, simple and efficient way to find performance bottlenecks"
date:   2015-02-17 19:05:45
categories:
- programming
tags:
- mysql
- database
- ubuntu
comments: true
---

A primary key is one column, or a combination of columns, that uniquely identifies each row. This query finds MySQL tables without one so you can review which tables have no declared row identifier. A missing key is worth investigating, but the result is an inventory, not evidence that a particular table is slow.

## Search across all databases (schemas) for tables without primary key

The first query checks all application databases, also called schemas, and leaves out MySQL’s system schemas.

```sql
SELECT 
    t.TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES AS t
LEFT JOIN INFORMATION_SCHEMA.KEY_COLUMN_USAGE AS k
ON (
       t.TABLE_NAME = k.TABLE_NAME
   AND k.CONSTRAINT_SCHEMA = t.TABLE_SCHEMA
   AND k.constraint_name = 'PRIMARY'
)
WHERE 
    t.TABLE_SCHEMA NOT IN ('information_schema', 'performance_schema', 'mysql', 'sys')
AND k.constraint_name IS NULL;
```

`INFORMATION_SCHEMA` is MySQL’s catalog of tables and their properties. For each table, the `LEFT JOIN` looks for a matching primary-key entry without discarding tables that have none. The final `IS NULL` test keeps those unmatched tables. The displayed value is only the table name, so it can be ambiguous if several schemas use the same name.

## Restrict search for tables without primary key to a specific database (schema)

```sql
SELECT 
    t.TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES AS t
LEFT JOIN INFORMATION_SCHEMA.KEY_COLUMN_USAGE AS k
ON (
       t.TABLE_NAME = k.TABLE_NAME
   AND k.CONSTRAINT_SCHEMA = t.TABLE_SCHEMA
   AND k.constraint_name = 'PRIMARY'
)
WHERE 
    t.TABLE_SCHEMA NOT IN ('information_schema', 'performance_schema', 'mysql', 'sys')
AND t.TABLE_SCHEMA = '<database name>' -- put database name here
AND k.constraint_name IS NULL;
```

An empty result means the query found no matching tables without a primary key in the selected scope.


