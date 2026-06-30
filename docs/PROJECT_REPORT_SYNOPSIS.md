# Project Report Synopsis

## Title

AI Resume Builder and Analyzer

## Introduction

AI Resume Builder and Analyzer is a web-based application designed to help students and job seekers create professional resumes and evaluate their resume quality. The system uses Python Flask for backend development, MySQL for database storage, SQLAlchemy ORM for database operations, and Bootstrap 5 for a responsive user interface.

The analyzer is implemented using rule-based AI logic. It does not depend on external APIs or paid services. It evaluates resume sections, checks missing information, analyzes keywords, calculates an ATS compatibility score, and generates improvement suggestions.

## Objectives

- To provide secure user registration and login.
- To allow users to create, edit, preview, print, and download resumes.
- To provide multiple resume templates.
- To analyze resumes using rule-based scoring logic.
- To provide ATS score, strengths, weaknesses, keyword analysis, and suggestions.
- To provide an admin panel for managing users and resumes.

## Problem Statement

Many students create resumes without understanding ATS compatibility, missing sections, keyword strength, or section quality. This project solves the problem by combining resume creation and rule-based resume analysis in one web application.

## Scope

The system can be used by students, freshers, training institutes, and placement departments. It supports resume generation and local analysis without requiring paid AI services.

## Technology Used

- Frontend: HTML, CSS, JavaScript, Bootstrap 5
- Backend: Python Flask
- Database: MySQL
- ORM: SQLAlchemy
- PDF Generation: ReportLab
- Authentication: Flask sessions and Werkzeug password hashing

## Main Modules

### User Authentication

Users can register, login, logout, and maintain authenticated sessions.

### Resume Builder

Users can enter personal details, career objective, skills, education, experience, projects, certifications, languages, and achievements.

### Resume Templates

The project includes professional, modern, and simple templates with live preview.

### AI Resume Analyzer

The analyzer gives a resume score out of 100 and checks ATS compatibility, missing sections, strengths, weaknesses, keywords, and suggestions.

### PDF and Print

Users can download resumes as PDFs and open a print-friendly resume view.

### Admin Panel

Admin can view dashboard statistics, users, resumes, and delete records.

## Scoring Logic

| Section | Marks |
| --- | ---: |
| Skills | 20 |
| Education | 15 |
| Experience | 20 |
| Projects | 15 |
| Certifications | 10 |
| Career Objective | 10 |
| Languages | 10 |

Total marks: 100

## Future Enhancements

- Job description matching
- Resume version history
- More templates
- Export to DOCX
- Placement department dashboard
- Multi-language resume support

## Conclusion

This project is suitable for a Final Year BCA submission because it demonstrates web development, database integration, authentication, admin management, PDF generation, and AI-style rule-based analysis without relying on external paid APIs.
