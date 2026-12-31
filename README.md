# Bookstorez MCP server: make and sell ebooks with Claude, ChatGPT, Gemini, Grok or Perplexity

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-harber-glaves-bookstorez-e5409f85/badge.svg)](https://www.tensorblock.co/mcp/servers/github-harber-glaves-bookstorez-e5409f85)

![Three pages of a puppy workbook made with the Bookstorez MCP server](assets/social.png)

Write a book with your AI. Get it back as a designed PDF with a cover, waiting in your own shop.

[Bookstorez](https://bookstorez.io) is a marketplace for ebooks, guides, workbooks, planners and printables. The Bookstorez MCP server connects the AI app you already use to your Bookstorez shop, so you can talk a book through, have it designed, and get it ready to sell without copying anything between tabs.

**You always have the last word.** Everything it makes is a draft. You read it, say it's your own work, and press Publish.

## What you can ask for

- "Help me write a short workbook for new dog owners from my training notes, and make it into a Bookstorez book."
- "Make a draft for this PDF: write a title and a description from what's in it, and price it at $9."
- "Look at my drafts and tell me what each one still needs before I can publish it."
- "What have I sold this month, and am I set up to be paid?"

There are longer ones in [docs/examples.md](docs/examples.md), and a full walk through in [How to make an ebook with ChatGPT or Claude](https://bookstorez.io/guides/selling/how-to-make-an-ebook-with-chatgpt-or-claude).

## Connect it

You need a Bookstorez shop first. It's free: [open one here](https://bookstorez.io/sell). Then add this address to your app, and press **Allow** when Bookstorez asks.

```
https://bookstorez.io/api/mcp
```

| App | How |
| --- | --- |
| **Claude** (web, desktop, phone) | Customize, then Connectors, Add, Add custom connector. Paste the address and press Connect. |
| **ChatGPT** | Plugins, then the plus button, Add custom MCP server. Paste the address and choose OAuth. In a new chat, type `@` and pick Bookstorez. |
| **Gemini** (web, then phone) | On a computer, open gemini.google.com, then Settings, Connected Apps, Add a custom app. Paste the address and press Next. In a chat, type `@` and pick Bookstorez. For now, Google offers this to adults in the US, in English. |
| **Grok** | Open grok.com/connectors, scroll to the bottom and press Add a custom connector. Name it bookstorez, paste the address, press Add MCP and sign in. |
| **Perplexity** | Plugins, then Add custom, Add MCP connector, Remote. Name it Bookstorez and paste the address. Under Advanced, choose OAuth and Streamable HTTP. Press Add as plugin, then Connect. |
| **Mistral** | Connectors, then Add Connector, Custom MCP Connector. Name it bookstorez, paste the address and press Connect. |
| **Claude Code** | `claude mcp add --transport http bookstorez https://bookstorez.io/api/mcp`, then type `/mcp` and sign in. |
| **Codex** | `codex mcp add bookstorez --url https://bookstorez.io/api/mcp` |
| **Cursor** | Add `{"mcpServers": {"bookstorez": {"url": "https://bookstorez.io/api/mcp"}}}` to `.cursor/mcp.json`. |
| **VS Code** | Run **MCP: Add Server** from the Command Palette, choose HTTP and paste the address. Sign in when it asks. |
| **Gemini CLI** | `gemini extensions install https://github.com/Harber-Glaves/bookstorez`, then type `/mcp auth bookstorez`. |

Some apps only let you add your own connections on certain plans or in certain countries. Step-by-step instructions for each app are at [bookstorez.io/connect-ai](https://bookstorez.io/connect-ai).

### As a Claude Code plugin

This adds the connection and three skills that show Claude how to make a good book and a good listing.

```
claude plugin marketplace add Harber-Glaves/bookstorez
claude plugin install bookstorez@bookstorez
```

## What it can do

| | Tools |
| --- | --- |
| **Books** | `get_book_guide`, `start_book`, `write_book_chapter`, `replace_book_chapter`, `finish_book`, `get_book`, `list_books` |
| **Products** | `list_products`, `get_product`, `create_draft`, `update_product`, `unpublish_product`, `delete_draft`, `list_categories` |
| **Files** | `add_file_from_link`, `start_file_upload`, `finish_file_upload`, `remove_file` |
| **Covers and pictures** | `add_image_from_link`, `start_image_upload`, `finish_image_upload`, `remove_picture` |
| **Your shop** | `get_shop`, `check_shop`, `get_sales`, `get_payouts` |

Your AI writes the words. Bookstorez lays them out, checks that every page fits, designs the cover and prints three PDFs: US Letter, A4 and a black and white version for printing at home.

## What it can change or delete

- It can change a draft, or a product you've taken off sale: the words, price, files and pictures.
- It can delete a draft that has never been published, along with its files. That can't be undone.
- It can take a product off sale. Only you can put it back.

## What it can't do

- Put anything on sale, or change a product that's on sale.
- See a buyer's name or email address.
- See your bank details, change where you're paid, or move money.

## Your information

The plugin is instructions and one web address. It runs nothing on your computer. What you ask for is sent to `bookstorez.io`, and only after you've signed in and pressed Allow. Your app can then read your shop's name, products, books, sales totals and payout status. Disconnect it whenever you like from [Connect your AI](https://bookstorez.io/dashboard/connect) in your dashboard, and it stops working straight away.

[Privacy](https://bookstorez.io/privacy) · [Terms](https://bookstorez.io/terms)

## Help

Email [hello@bookstorez.io](mailto:hello@bookstorez.io) or [open an issue](https://github.com/Harber-Glaves/bookstorez/issues). Please don't put order numbers or anything private in an issue, because anyone can read them.

## Licence

The files here are under the [MIT licence](LICENSE). The Bookstorez name, logo and website are not. Bookstorez is run by Harber Glaves Trading Ltd, company number 16605946, registered in England and Wales.
