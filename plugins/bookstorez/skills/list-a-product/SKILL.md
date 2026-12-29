---
name: list-a-product
description: Get a finished PDF, EPUB, template or printable ready to sell on Bookstorez, with its title, description, category, price, cover and pictures. Use when someone has a file they want to sell or wants an existing Bookstorez draft improved.
---

# List a product on Bookstorez

1. Read the file if you can, so what you write is true to what's in it. If you can't, ask what's inside.
2. Call `list_categories` and `get_shop` for the categories and the plan's limits.
3. Write a title that says what it is, and a description that says who it's for, what's in it and what they'll get from it. Keep to what's really there: no made-up reviews, results or page counts.
4. Agree the price, then call `create_draft`. If the draft already exists, find it with `list_products` and use `update_product`.
5. Add the file:
   - from the chat or a public link: `add_file_from_link`
   - from this computer: `start_file_upload`, send the file to the address it gives, then `finish_file_upload`
6. Add a cover or pictures in the same way: `add_image_from_link`, or `start_image_upload` and `finish_image_upload`.
7. Call `check_shop` to see if anything is missing, then give them the link to check it and publish it.

A product that's on sale can't be changed here. If they want to change one, `unpublish_product` takes it off sale, and only when they say so.
