# Evalytics sitemap (recon)

- **Status:** built from the application source, **not yet checked on the live app**. Tick "Seen live?" as you walk each page.
- **App version:** 1.1.0 (the `VERSION` file in the source and the footer of the live site agree).
- **Method:** every route definition in the source was parsed, and the public pages (`/`, `/login`, `/pricing`) were read on 2026-11-28. No logged-in page was opened.
- **Routes listed here:** 118. Internal operator tools and a few token and maintenance endpoints are deliberately not listed. They are not part of the academy-facing product.
- **Module column:** M05 is split in this file. **M05a** is manual question entry and editing (in scope, needed for every exam test). **M05b** is upload and AI extraction (out of scope, ADR-0001).
- **Rate limits** below are from the code. Automation must stay far under them (see `docs/governance/CAPACITY-RULES.md`).

## Roles

The code has two roles, `student` and `teacher`. Pages are protected by `student_required` and `teacher_required`, which send the wrong role to the other role's dashboard. The academy owner is the academy's primary teacher. Who may approve new teachers is **to verify** on the live app.

## 1. Public pages, sign-in and onboarding

| Path                      | Methods  | Access    | Module   | What it does                                              | Seen live? |
| ------------------------- | -------- | --------- | -------- | --------------------------------------------------------- | ---------- |
| `/`                       | GET      | Public    | M01      | Landing page                                              | [ ]        |
| `/register`               | GET/POST | Public    | M01, M04 | Create an account (only students on an academy subdomain) | [ ]        |
| `/login`                  | GET/POST | Public    | M02      | Central sign-in; the email finds the academy              | [ ]        |
| `/teacher-login`          | GET/POST | Public    | M02      | Teacher sign-in                                           | [ ]        |
| `/logout`                 | POST     | Any login | M02      | Sign out                                                  | [ ]        |
| `/refresh-csrf`           | GET      | Any login | M02      | Refresh the CSRF token                                    | [ ]        |
| `/settings`               | GET/POST | Any login | M02      | Account settings and academy memberships                  | [ ]        |
| `/settings/join-academy`  | POST     | Any login | M04      | Student asks to join another academy                      | [ ]        |
| `/create-academy`         | GET/POST | Public    | M01      | Register a new academy                                    | [ ]        |
| `/join`                   | GET      | Public    | M04      | Handles the invite-code form on the login page            | [ ]        |
| `/join/<code>`            | GET/POST | Public    | M04      | Student sign-up with an invite link or code               | [ ]        |
| `/forgot-password`        | GET/POST | Public    | M02      | Request a password reset email                            | [ ]        |
| `/reset-password/<token>` | GET/POST | Public    | M02      | Set a new password from the emailed link                  | [ ]        |
| `/pricing`                | GET      | Public    | M17      | Pricing calculator                                        | [ ]        |
| `/api/pricing-config`     | GET      | Public    | M17      | Pricing rates as JSON for the calculator                  | [ ]        |
| `/manifest.json`          | GET      | Public    | -        | Web app manifest for the academy                          | [ ]        |

## 2. Student area

| Path                                                         | Methods | Access  | Module | What it does                                      | Seen live? |
| ------------------------------------------------------------ | ------- | ------- | ------ | ------------------------------------------------- | ---------- |
| `/student/dashboard`                                         | GET     | Student | M11    | Dashboard                                         | [ ]        |
| `/student/courses`                                           | GET     | Student | M04    | List subjects and enrollment status               | [ ]        |
| `/student/courses/<int:subject_id>/request`                  | POST    | Student | M04    | Request enrollment in a subject                   | [ ]        |
| `/student/courses/<int:subject_id>/cancel`                   | POST    | Student | M04    | Cancel a pending enrollment request               | [ ]        |
| `/student/exam/<int:subject_id>/start`                       | POST    | Student | M10    | Start or resume an exam                           | [ ]        |
| `/student/exam/<int:exam_id>`                                | GET     | Student | M10    | The exam screen                                   | [ ]        |
| `/student/exam/<int:exam_id>/save`                           | POST    | Student | M10    | Auto-save one answer (called about every 5 s)     | [ ]        |
| `/student/exam/<int:exam_id>/submit`                         | POST    | Student | M10    | Submit the exam and calculate the score           | [ ]        |
| `/student/result/<int:exam_id>`                              | GET     | Student | M11    | Result of one exam, with answers and explanations | [ ]        |
| `/student/results`                                           | GET     | Student | M11    | All results, trends and section analytics         | [ ]        |
| `/student/history`                                           | GET     | Student | M11    | Old URL, redirects to Results                     | [ ]        |
| `/student/assignments/<int:assignment_id>/request-reattempt` | POST    | Student | M12    | Ask the teacher for another attempt               | [ ]        |
| `/student/leaderboard`                                       | GET     | Student | M11    | Per-subject ranking by best attempt               | [ ]        |

## 3. Teacher area

Grouped by function. The routes are under `/teacher`.

### Dashboard

| Path                 | Methods | Access  | Module | What it does | Seen live? |
| -------------------- | ------- | ------- | ------ | ------------ | ---------- |
| `/teacher/dashboard` | GET     | Teacher | M11    | Dashboard    | [ ]        |

### Subjects (courses), sections and marking defaults

| Path                                                                  | Methods  | Access  | Module | What it does       | Seen live? |
| --------------------------------------------------------------------- | -------- | ------- | ------ | ------------------ | ---------- |
| `/teacher/subjects`                                                   | GET      | Teacher | M08    | Subjects           | [ ]        |
| `/teacher/subjects/new`                                               | GET/POST | Teacher | M08    | Subject new        | [ ]        |
| `/teacher/subjects/<int:subject_id>/edit`                             | GET/POST | Teacher | M08    | Subject edit       | [ ]        |
| `/teacher/subjects/<int:subject_id>/delete`                           | POST     | Teacher | M08    | Subject delete     | [ ]        |
| `/teacher/subjects/<int:subject_id>/sections/<section_id>/delete-all` | POST     | Teacher | M05a   | Section delete all | [ ]        |

### Question bank: manual entry and editing (M05a)

| Path                                                                               | Methods  | Access  | Module | What it does               | Seen live? |
| ---------------------------------------------------------------------------------- | -------- | ------- | ------ | -------------------------- | ---------- |
| `/teacher/subjects/<int:subject_id>/questions`                                     | GET      | Teacher | M05a   | Subject questions          | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/api`                                 | GET      | Teacher | M05a   | Questions api              | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/new`                                 | GET/POST | Teacher | M05a   | Question new               | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/<int:question_id>/edit`              | GET/POST | Teacher | M05a   | Question edit              | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/<int:question_id>/delete`            | POST     | Teacher | M05a   | Question delete            | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/<int:question_id>/toggle-review`     | POST     | Teacher | M05a   | Question toggle review     | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/<int:question_id>/mark-old-syllabus` | POST     | Teacher | M05a   | Question mark old syllabus | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/<int:question_id>/set-difficulty`    | POST     | Teacher | M05a   | Question set difficulty    | [ ]        |
| `/teacher/subjects/<int:subject_id>/questions/bulk-delete`                         | POST     | Teacher | M05a   | Question bulk delete       | [ ]        |

### AI explanation for a question (M06, in scope)

| Path                                                                                  | Methods | Access  | Module | What it does                                | Seen live? |
| ------------------------------------------------------------------------------------- | ------- | ------- | ------ | ------------------------------------------- | ---------- |
| `/teacher/subjects/<int:subject_id>/questions/<int:question_id>/generate-explanation` | POST    | Teacher | M06    | Generate an AI explanation for one question | [ ]        |

### Question upload and AI extraction (M05b, out of scope)

| Path                                                           | Methods  | Access  | Module | What it does            | Seen live? |
| -------------------------------------------------------------- | -------- | ------- | ------ | ----------------------- | ---------- |
| `/teacher/subjects/<int:subject_id>/upload/quota`              | GET      | Teacher | M05b   | Upload quota            | [ ]        |
| `/teacher/subjects/<int:subject_id>/upload`                    | GET/POST | Teacher | M05b   | Upload                  | [ ]        |
| `/teacher/subjects/<int:subject_id>/upload/processing/<token>` | GET      | Teacher | M05b   | Upload processing       | [ ]        |
| `/teacher/subjects/<int:subject_id>/upload/status/<token>`     | GET      | Teacher | M05b   | Upload status           | [ ]        |
| `/teacher/subjects/<int:subject_id>/upload/cancel/<token>`     | POST     | Teacher | M05b   | Upload cancel           | [ ]        |
| `/teacher/subjects/<int:subject_id>/upload/preview/<token>`    | GET/POST | Teacher | M05b   | Upload preview          | [ ]        |
| `/teacher/subjects/<int:subject_id>/upload/preview-generate`   | POST     | Teacher | M05b   | Upload preview generate | [ ]        |
| `/teacher/subjects/<int:subject_id>/upload/preview-image`      | POST     | Teacher | M05b   | Upload preview image    | [ ]        |

### Test papers (M08)

| Path                                                                              | Methods  | Access  | Module | What it does                  | Seen live? |
| --------------------------------------------------------------------------------- | -------- | ------- | ------ | ----------------------------- | ---------- |
| `/teacher/tests`                                                                  | GET      | Teacher | M08    | All tests                     | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests`                                        | GET      | Teacher | M08    | Subject tests                 | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/new`                                    | GET/POST | Teacher | M08    | Test new                      | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/select-questions`                       | GET/POST | Teacher | M08    | Test select questions         | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/select-questions/section/<section_key>` | GET      | Teacher | M08    | Test select section questions | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/edit`                     | POST     | Teacher | M08    | Test edit                     | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/edit-question`            | POST     | Teacher | M08    | Test question edit            | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/delete`                   | POST     | Teacher | M08    | Test delete                   | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>`                          | GET      | Teacher | M08    | Test detail                   | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/remove-question`          | POST     | Teacher | M08    | Test question remove          | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/add-questions`            | GET/POST | Teacher | M08    | Test add questions            | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/answer-sheet`             | GET      | Teacher | M08    | Test answer sheet             | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/print`                    | GET      | Teacher | M08    | Test print                    | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/download-docx`            | GET      | Teacher | M08    | Test download docx            | [ ]        |
| `/teacher/subjects/<int:subject_id>/tests/<int:test_id>/swap-question`            | POST     | Teacher | M08    | Test swap question            | [ ]        |
| `/teacher/tests/copy`                                                             | POST     | Teacher | M08    | Test copy                     | [ ]        |
| `/teacher/tests/json`                                                             | GET      | Teacher | M08    | Tests json                    | [ ]        |

### AI question generation (not in the module inventory)

| Path                                                   | Methods  | Access  | Module                                    | What it does       | Seen live? |
| ------------------------------------------------------ | -------- | ------- | ----------------------------------------- | ------------------ | ---------- |
| `/teacher/subjects/<int:subject_id>/tests/ai-generate` | GET/POST | Teacher | AI question generation (not in inventory) | Generate questions | [ ]        |

### Scheduling and assignments (M09)

| Path                                              | Methods  | Access  | Module | What it does            | Seen live? |
| ------------------------------------------------- | -------- | ------- | ------ | ----------------------- | ---------- |
| `/teacher/assignments/past`                       | GET      | Teacher | M09    | Assignments past        | [ ]        |
| `/teacher/assignments`                            | GET/POST | Teacher | M09    | Assignments             | [ ]        |
| `/teacher/assignments/<int:assignment_id>/delete` | POST     | Teacher | M09    | Assignment delete       | [ ]        |
| `/teacher/assignments/cancel-group`               | POST     | Teacher | M09    | Assignment cancel group | [ ]        |
| `/teacher/assignments/<int:assignment_id>/json`   | GET      | Teacher | M09    | Assignment json         | [ ]        |

### Enrollments, academy join requests and batches (M04)

| Path                                                                               | Methods | Access  | Module | What it does               | Seen live? |
| ---------------------------------------------------------------------------------- | ------- | ------- | ------ | -------------------------- | ---------- |
| `/teacher/enrollments`                                                             | GET     | Teacher | M04    | Enrollments                | [ ]        |
| `/teacher/enrollments/<int:enrollment_id>/review`                                  | POST    | Teacher | M04    | Enrollment review          | [ ]        |
| `/teacher/enrollments/bulk-review`                                                 | POST    | Teacher | M04    | Enrollment bulk review     | [ ]        |
| `/teacher/enrollments/academy-join/<int:req_id>/approve`                           | POST    | Teacher | M04    | Approve academy join       | [ ]        |
| `/teacher/enrollments/academy-join/<int:req_id>/reject`                            | POST    | Teacher | M04    | Reject academy join        | [ ]        |
| `/teacher/subjects/<int:subject_id>/enrolled-students`                             | GET     | Teacher | M04    | Enrolled students json     | [ ]        |
| `/teacher/enrollments/search`                                                      | GET     | Teacher | M04    | Enrollment search          | [ ]        |
| `/teacher/enrollments/batch/<batch_id>/students`                                   | GET     | Teacher | M04    | Enrollment batch students  | [ ]        |
| `/teacher/enrollments/<int:enrollment_id>/set-batch`                               | POST    | Teacher | M04    | Enrollment set batch       | [ ]        |
| `/teacher/enrollments/<int:enrollment_id>/restore`                                 | POST    | Teacher | M04    | Enrollment restore         | [ ]        |
| `/teacher/enrollments/<int:enrollment_id>/unenroll`                                | POST    | Teacher | M04    | Enrollment unenroll        | [ ]        |
| `/teacher/batches`                                                                 | GET     | Teacher | M04    | Batches                    | [ ]        |
| `/teacher/batches/new`                                                             | POST    | Teacher | M04    | Batch new                  | [ ]        |
| `/teacher/batches/<int:batch_id>/delete`                                           | POST    | Teacher | M04    | Batch delete               | [ ]        |
| `/teacher/batches/<int:batch_id>/remove-student/<int:student_id>/<int:subject_id>` | POST    | Teacher | M04    | Batch remove student       | [ ]        |
| `/teacher/batches/<int:target_batch_id>/add-student`                               | POST    | Teacher | M04    | Batch add student          | [ ]        |
| `/teacher/batches/json`                                                            | GET     | Teacher | M04    | Batches json               | [ ]        |
| `/teacher/batches/<int:batch_id>/students-for-subject/<int:subject_id>`            | GET     | Teacher | M04    | Batch students for subject | [ ]        |

### Teacher approvals (M03)

| Path                                              | Methods | Access  | Module | What it does     | Seen live? |
| ------------------------------------------------- | ------- | ------- | ------ | ---------------- | ---------- |
| `/teacher/pending-teachers`                       | GET     | Teacher | M03    | Pending teachers | [ ]        |
| `/teacher/pending-teachers/<int:user_id>/approve` | POST    | Teacher | M03    | Approve teacher  | [ ]        |
| `/teacher/pending-teachers/<int:user_id>/reject`  | POST    | Teacher | M03    | Reject teacher   | [ ]        |

### Re-attempt requests (M12)

| Path                                               | Methods | Access  | Module | What it does       | Seen live? |
| -------------------------------------------------- | ------- | ------- | ------ | ------------------ | ---------- |
| `/teacher/reattempt-requests`                      | GET     | Teacher | M12    | Reattempt requests | [ ]        |
| `/teacher/reattempt-requests/<int:req_id>/approve` | POST    | Teacher | M12    | Reattempt approve  | [ ]        |
| `/teacher/reattempt-requests/<int:req_id>/deny`    | POST    | Teacher | M12    | Reattempt deny     | [ ]        |

### Reports and analytics (M11)

| Path                                  | Methods | Access  | Module | What it does      | Seen live? |
| ------------------------------------- | ------- | ------- | ------ | ----------------- | ---------- |
| `/teacher/reports`                    | GET     | Teacher | M11    | Reports           | [ ]        |
| `/teacher/reports/<int:subject_id>`   | GET     | Teacher | M11    | Report detail     | [ ]        |
| `/teacher/reports/exam/<int:exam_id>` | GET     | Teacher | M11    | View student exam | [ ]        |

### Academy settings (M01)

| Path                                             | Methods  | Access  | Module | What it does                 | Seen live? |
| ------------------------------------------------ | -------- | ------- | ------ | ---------------------------- | ---------- |
| `/teacher/academy-settings`                      | GET/POST | Teacher | M01    | Academy settings             | [ ]        |
| `/teacher/academy-settings/remove-logo`          | POST     | Teacher | M01    | Academy remove logo          | [ ]        |
| `/teacher/academy-settings/test-email`           | POST     | Teacher | M01    | Academy test email           | [ ]        |
| `/teacher/academy-settings/regenerate-join-code` | POST     | Teacher | M01    | Academy regenerate join code | [ ]        |

### Genie assistant (M13, out of scope)

| Path                    | Methods | Access  | Module | What it does                       | Seen live? |
| ----------------------- | ------- | ------- | ------ | ---------------------------------- | ---------- |
| `/teacher/genie`        | GET     | Teacher | M13    | Genie                              | [ ]        |
| `/teacher/genie/warmup` | POST    | Teacher | M13    | Genie warmup                       | [ ]        |
| `/teacher/genie/ask`    | POST    | Teacher | M13    | Ask the Genie assistant a question | [ ]        |

### Equation converter (M07, out of scope)

| Path                                  | Methods | Access  | Module | What it does        | Seen live? |
| ------------------------------------- | ------- | ------- | ------ | ------------------- | ---------- |
| `/teacher/equation-converter`         | GET     | Teacher | M07    | Equation converter  | [ ]        |
| `/teacher/equation-converter/convert` | POST    | Teacher | M07    | Convert an equation | [ ]        |

### Activity log (M15)

| Path                 | Methods | Access  | Module | What it does | Seen live? |
| -------------------- | ------- | ------- | ------ | ------------ | ---------- |
| `/teacher/activity/` | GET     | Teacher | M15    | Landing page | [ ]        |

## 4. Shared pages

| Path                   | Methods  | Access    | Module                       | What it does    | Seen live? |
| ---------------------- | -------- | --------- | ---------------------------- | --------------- | ---------- |
| `/feedback/`           | GET/POST | Any login | M16                          | Report          | [ ]        |
| `/survey/login/<role>` | GET/POST | Public    | UX survey (not in inventory) | Survey login    | [ ]        |
| `/survey/`             | GET      | Public    | UX survey (not in inventory) | Survey index    | [ ]        |
| `/survey/<role>`       | GET/POST | Public    | UX survey (not in inventory) | Survey form     | [ ]        |
| `/survey/thankyou`     | GET      | Public    | UX survey (not in inventory) | Survey thankyou | [ ]        |

## 5. Rate limits found in the code

| Where                                    | Limit                                      |
| ---------------------------------------- | ------------------------------------------ |
| Student sign-in `/login` (POST)          | 20 per minute, 100 per hour                |
| Teacher sign-in `/teacher-login`         | 10 per minute, 50 per hour                 |
| Register `/register` (POST)              | 10 per minute, 50 per hour                 |
| Forgot password                          | 5 per minute, 20 per hour                  |
| Reset password                           | 10 per minute, 30 per hour                 |
| Exam auto-save `/student/exam/<id>/save` | 90 per minute                              |
| Exam submit `/student/exam/<id>/submit`  | 5 per minute                               |
| Question upload                          | 20 per hour (status checks 120 per minute) |
| Genie `ask`                              | 30 per minute, 300 per day                 |
| Equation converter                       | 60 per minute                              |

## 6. Features found in the code that are not in the module inventory

- **Batches** (groups of students per subject): part of M04, but needs its own test cases.
- **Test papers can be printed, downloaded as DOCX, and have an answer sheet** (M08).
- **AI question generation** (`/teacher/subjects/<id>/tests/ai-generate`): an AI feature that is not in M01-M18. Out of scope for now.
- **Extended exam window:** by default a student can start an exam from the scheduled time until 23:59 IST the next day, not just for the exam's length (see the student workflows).
- **Email notifications** for assignments, results and cancellations (M09, M11).
- **Web app (PWA) support:** a manifest and a service worker.
- **UX survey** (`/survey`) and the **academy logo and branding** settings.
- **Previous-year-question and default question bank** features appear in the database migrations. Not visible in the routes listed here.

## 7. How to finish the recon

1. Sign in as each role on your own academy and visit every page in the tables. Tick "Seen live?".
2. Where the live app differs from this file (a page missing, a different path, another rule), write it in the notes column and tell me, so I can update the file and the module list.
3. Keep to one user and a few page loads at a time (capacity rules).
