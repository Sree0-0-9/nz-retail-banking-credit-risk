-- SQLite 3.28+. A balance is a stock: never sum snapshots across months.
CREATE TABLE book (
    month TEXT, loan TEXT, product TEXT NOT NULL, region TEXT NOT NULL,
    balance INTEGER NOT NULL CHECK(balance > 0),
    dpd INTEGER NOT NULL CHECK(dpd >= 0),
    PRIMARY KEY(month,loan)
);
CREATE VIEW movements AS
WITH history AS (
  SELECT *, LAG(dpd) OVER w AS prev, LAG(month) OVER w AS prior_month
  FROM book WINDOW w AS (PARTITION BY loan ORDER BY month)
)
SELECT *,
  CASE WHEN dpd >= 90 THEN '90+' WHEN dpd >= 60 THEN '60-89'
       WHEN dpd >= 30 THEN '30-59' WHEN dpd > 0 THEN '01-29' ELSE '00' END AS bucket,
  CASE WHEN prev IS NULL OR date(prior_month,'+1 month') <> month THEN 'No baseline'
       WHEN prev < 30 AND dpd >= 30 THEN 'Entered'
       WHEN prev >= 30 AND dpd < 30 THEN 'Exited'
       WHEN prev >= 30 THEN 'Remained' ELSE 'Below' END AS transition
FROM history;

CREATE VIEW risk AS
SELECT month, product, region, count(*) AS loans, sum(balance) AS drawn,
 sum(CASE WHEN dpd>=30 THEN balance ELSE 0 END) AS late,
 sum(CASE WHEN dpd>=90 THEN balance ELSE 0 END) AS severe,
 sum(transition='Entered') AS entered, sum(transition='Exited') AS exited,
 sum(dpd>=30) AS overdue, sum(transition='No baseline') AS unknowns
FROM movements GROUP BY month,product,region;
