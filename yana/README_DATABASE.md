# Database setup (Supabase) - admin side

**Status: code written, NOT yet tested against a live Supabase project.**
Follow the steps and the checklist at the bottom before presenting.

## 1. Create the project
1. https://supabase.com -> New project (free tier is fine). Wait until it is ready.
2. Project Settings -> API: copy the **Project URL** and the **anon / publishable key**.
   Never use or share the `service_role` key.

## 2. Create tables, security and demo data
Supabase -> SQL Editor -> New query. Run each file's contents, in this order:
1. `supabase/schema.sql`  (tables + Row Level Security; safe to re-run)
2. `supabase/seed.sql`    (8 fictional students, 6 departments, all flagged `is_demo`; safe to re-run, never deletes)

## 3. Create the admin login
1. Authentication -> Users -> **Add user** -> email + password (tick "Auto Confirm").
2. Authentication -> Sign In / Providers -> **turn OFF "Allow new users to sign up"**.
3. SQL Editor, grant the role (use your admin email):
```sql
update auth.users
set raw_app_meta_data = coalesce(raw_app_meta_data, '{}'::jsonb) || '{"role":"admin"}'
where email = 'YOUR-ADMIN-EMAIL';
```
Without this role, RLS returns no rows and the app shows "not authorised".
(If the email matches a local HOD record, e.g. hod.cse@college.edu, the app opens the HOD-scoped view.)

## 4. Configure and run
```bash
cp .env.example .env.local     # then fill in the two VITE_ values
pnpm install                   # installs @supabase/supabase-js
pnpm dev                       # http://localhost:3000
pnpm build                     # production build check
```
Restart `pnpm dev` after editing `.env.local`.

## What is connected to the database
- Admin -> **Student Directory**: list, search, filters, add, edit, delete, status change.
- Admin -> **Departments**: list/edit (name, HOD fields, building, year, IVR extension, status).
- Student and teacher **counts** per department are calculated from real rows.

## What is NOT connected (still local demo data in the browser)
- Student/parent portal (login, attendance, results, fees, timetable, profile, voice assistant)
- Teachers, HODs, IVR menus, announcements, notifications, activity logs, college info
- Bulk upload (validates a CSV only; saves nothing; UI now says so)
- Dashboard "call volume" and similar IVR figures (hardcoded, not database data)

## Security status - NOT production-ready
- Database tables are protected by RLS: only a signed-in user with `app_metadata.role = 'admin'` can read/write. The public key alone gets nothing.
- No credentials are in source. Hardcoded admin passwords and one-click admin/HOD login buttons were removed.
- **Still insecure (student/parent portal):** it uses local demo data and the old login, including a `PIN 1234` backdoor and plaintext PINs in mock data. Do not put real student data there.
- **HOD scoping is UI-only.** Any admin-role account can access all departments at the database level.
- Needed for production: Supabase Auth for students/parents, per-department RLS, remove the PIN backdoor, move teachers/attendance/results/fees into the database.

## Test checklist (do these on your machine)
1. Sign in at /login -> Admin tab with your admin email/password.
2. Student Directory lists the 8 demo students.
3. Add a student -> appears; refresh the page -> still there.
4. Edit it -> change persists after refresh.
5. Search a name; filter by department/year/status.
6. Add a duplicate roll number -> friendly error shown.
7. Departments page shows counts matching the directory.
8. Stop internet / use a wrong URL in `.env.local` -> error banner with Retry, no crash.
9. Delete the test student; sign out; confirm /admin pages redirect to login.
