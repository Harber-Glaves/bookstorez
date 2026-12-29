---
name: make-a-book
description: Write an ebook, guide, workbook, journal or planner with someone and have Bookstorez turn it into a designed PDF with a cover. Use when someone wants to make, write or design a book, workbook or printable guide to sell or share.
---

# Make a book with Bookstorez

The person knows the subject. You write it well, and Bookstorez designs and prints it.

## Before you write

1. Call `get_book_guide`. It lists the kinds of page, the styles and the limits, and it is always up to date.
2. Find out who the book is for, what they'll be able to do after reading it, and what the person already knows, has done or has written down. Ask for their notes. One or two good questions are better than a form.
3. Agree a title, the chapters and a style. Show the plan in a few lines.
4. Say that starting the book uses one of their plan's books for the month. When they're happy, call `start_book` once.

## Writing

- Ask `get_book_guide` for the exact shape of the page types you've picked, using `page_types`.
- Send each chapter with `write_book_chapter`, in order. If something is sent back, fix what it names and send that chapter again.
- Use the person's own stories, figures and way of talking. Never make up facts, studies, prices, quotes or people.
- If anything comes back under `to_check`, ask the person about it, or take it out.
- Give readers things to do as well as read: steps, checklists, pages to fill in. Vary them from chapter to chapter.
- To change a chapter later, use `replace_book_chapter`.

## Finishing

1. Call `finish_book` when every chapter is in. Printing takes a few minutes.
2. Call `get_book` to see if it's ready. Don't call it over and over: wait a minute between checks.
3. Help with the listing: title, description, category and price, using `update_product`.
4. Give them the link. They read the book, confirm it's their own work, and publish it themselves.
