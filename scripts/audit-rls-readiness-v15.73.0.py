#!/usr/bin/env python3
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[1]
sql=(ROOT/"supabase/audit-rls-readonly-v15.73.0.sql").read_text(encoding="utf-8").lower()
checks=[]
def c(n,ok): checks.append((n,bool(ok)))
for forbidden in ["insert into","update ","delete from","alter table","create table","drop table","truncate "]:
 c("SQL sans instruction mutante "+forbidden,forbidden not in sql)
c("inspection pg_class et relrowsecurity","relrowsecurity" in sql and "pg_class" in sql)
c("inspection des politiques RLS","pg_policies" in sql and "with_check" in sql)
c("inspection privilèges tables","role_table_grants" in sql)
c("inspection fonctions SECURITY DEFINER","prosecdef" in sql and "pg_get_functiondef" in sql)
c("inspection privilèges EXECUTE","routine_privileges" in sql)
c("inspection triggers","information_schema.triggers" in sql)
c("liste tables applicatives","student_progress" in sql and "student_login_attempts" in sql and "families" in sql)
html=(ROOT/"index.html").read_text(encoding="utf-8")
c("pied de page V15.73.0","Version <strong>15.73.0</strong>" in html)
c("cache SW V15.73.0","cap-ce1d-2027-v15-73-0" in (ROOT/"service-worker.js").read_text())
c("manifest V15.73.0",json.loads((ROOT/"manifest.webmanifest").read_text())["version"]=="15.73.0")
c("README conserve historique V15.72.0","## V15.72.0" in (ROOT/"README.md").read_text())
for n,ok in checks: print(("OK   " if ok else "FAIL ")+n)
print(f"Contrôles : {sum(x for _,x in checks)}/{len(checks)}")
sys.exit(0 if all(x for _,x in checks) else 1)
