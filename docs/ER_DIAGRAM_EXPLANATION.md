# ER Diagram Explanation

## Entities

The system has two main entities:

1. User
2. Resume

## User Entity

The `users` table stores registered users and admin accounts.

| Attribute | Description |
| --- | --- |
| id | Primary key |
| full_name | Name of the user |
| email | Unique login email |
| password_hash | Secure hashed password |
| is_admin | Identifies admin users |
| created_at | Account creation date |

## Resume Entity

The `resumes` table stores resume details created by users.

| Attribute | Description |
| --- | --- |
| id | Primary key |
| user_id | Foreign key referencing users.id |
| full_name | Candidate name |
| email | Candidate email |
| phone | Candidate phone number |
| address | Candidate address |
| career_objective | Career objective text |
| skills | Skills list |
| education | Education details |
| experience | Experience details |
| projects | Project details |
| certifications | Certification details |
| languages | Known languages |
| achievements | Achievements |
| template | Selected resume template |
| created_at | Resume creation date |
| updated_at | Last update date |

## Relationship

One user can create many resumes.

Relationship:

```text
User 1 -------- N Resume
```

Foreign key:

```text
resumes.user_id references users.id
```

Delete rule:

```text
ON DELETE CASCADE
```

This means when an admin deletes a user, all resumes created by that user are also deleted.

## Text ER Diagram

```text
+-------------------+             +----------------------+
| users             |             | resumes              |
+-------------------+             +----------------------+
| id PK             | 1         N | id PK                |
| full_name         |-------------| user_id FK           |
| email UNIQUE      |             | full_name            |
| password_hash     |             | email                |
| is_admin          |             | phone                |
| created_at        |             | address              |
+-------------------+             | career_objective     |
                                  | skills               |
                                  | education            |
                                  | experience           |
                                  | projects             |
                                  | certifications       |
                                  | languages            |
                                  | achievements         |
                                  | template             |
                                  | created_at           |
                                  | updated_at           |
                                  +----------------------+
```

## Mermaid ER Diagram

```mermaid
erDiagram
    USERS ||--o{ RESUMES : creates
    USERS {
        int id PK
        varchar full_name
        varchar email UK
        varchar password_hash
        boolean is_admin
        datetime created_at
    }
    RESUMES {
        int id PK
        int user_id FK
        varchar full_name
        varchar email
        varchar phone
        varchar address
        text career_objective
        text skills
        text education
        text experience
        text projects
        text certifications
        text languages
        text achievements
        varchar template
        datetime created_at
        datetime updated_at
    }
```
