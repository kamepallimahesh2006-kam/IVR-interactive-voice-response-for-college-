# AI-Based IVR System for College (`ivr-college-pwa`)

An AI-powered Interactive Voice Response (IVR) and Progressive Web App (PWA) portal for colleges, enabling students, parents, and administrators to access academic information through voice queries and a web dashboard.

## Overview

The system combines a multilingual voice assistant (English, Telugu, and Hindi) with a student/parent self-service portal and an enterprise admin/HOD console. Users can query attendance, exam schedules, results, fee status, timetables, and college announcements via voice or touch, while administrators can manage departments, students, and IVR configurations.

## Key Features

### Student & Parent Portal
- **IVR Voice Assistant & Voice Search:** Browser-based speech recognition and Text-to-Speech (TTS) via the Web Speech API, with multilingual responses (English, Telugu, Hindi) and visual voice feedback.
- **Academic Modules:** View attendance, semester results, class timetable, exam schedules, fee status, announcements, notifications, and college information.
- **Account & PIN Access:** Login, first-time setup, forgot PIN, and change PIN workflows.

### Admin & HOD Console
- **Student Directory & Departments:** Full CRUD management for students and departments backed by Supabase PostgreSQL with Row Level Security (RLS).
- **Management Modules:** IVR integration configuration, teachers, HODs, user access control, announcements, notifications, CSV data upload validation, reports & analytics, and security schema overview.

## Tech Stack

- **Frontend:** React 18, React Router v6, Vite 5, Tailwind CSS 3
- **UI & Visualization:** Lucide React, Recharts
- **Utilities:** jsPDF, html2canvas, PapaParse
- **Voice & AI:** Web Speech API (`SpeechRecognition` & `speechSynthesis`), natural-language query resolver (`aiService.js`)
- **Backend / Database:** Supabase (`@supabase/supabase-js`) with Row Level Security

## Project Structure

```text
.
├── README.md
└── yana/
    ├── public/                 # Static assets, manifest, logos, schedules
    ├── src/
    │   ├── components/         # Shared layout (Header, BottomNav) & VoiceVisualizer
    │   ├── context/            # AuthContext, VoiceContext, ThemeContext, AppContext
    │   ├── pages/              # Student/parent screens & admin/ console pages
    │   └── services/           # aiService, speechRecognition, ttsService, supabaseClient, etc.
    ├── supabase/
    │   ├── schema.sql          # Database tables and RLS policies
    │   └── seed.sql            # Demo seed data
    ├── .env.example            # Environment variable template
    ├── package.json
    └── README_DATABASE.md      # Detailed Supabase setup & security notes
```

## Getting Started

All application source files live inside the `yana/` directory.

1. **Install dependencies**
   ```bash
   cd yana
   pnpm install
   ```
   *(You can also use `npm install` if you prefer npm.)*

2. **Configure environment variables**
   ```bash
   cp .env.example .env.local
   ```
   Fill in `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY` in `yana/.env.local`. Never expose your `service_role` key in client configuration.

3. **Set up the database (optional for Admin Supabase features)**
   Follow the instructions in [`yana/README_DATABASE.md`](yana/README_DATABASE.md) to run `supabase/schema.sql`, `supabase/seed.sql`, and configure an admin user in Supabase Auth.

4. **Run the development server**
   ```bash
   pnpm dev
   ```

5. **Build for production**
   ```bash
   pnpm build
   ```

## Database & Current Status

- **Connected to Supabase:** Admin **Student Directory** and **Departments** pages (with RLS requiring `app_metadata.role = 'admin'`).
- **Local Demo Data:** The student/parent portal and remaining admin modules currently run on local demo data in the browser. See [`yana/README_DATABASE.md`](yana/README_DATABASE.md) for full details and production-readiness notes.
