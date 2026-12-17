#!/usr/bin/env python3
"""Writes the static pages of sherin.dev from the app list below.

The output (site/index.html, site/404.html and one folder per app) is committed, so deploying needs no build step.
Run it after changing an app:  python3 scripts/build.py
"""

import hashlib
import struct
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
GITHUB = "https://github.com/SherinBloemendaal"
YEAR = 2026


def release(repo: str, name: str) -> str:
    return f"https://github.com/{repo}/releases/latest/download/{name}"


def mac(app: str, kind: str = "mac") -> str:
    """The Mac download of an app. Its DMG carries the version in its name, so no fixed file name
    exists; the install Worker (the `dns` repository) redirects this path to the latest one."""
    return f"/{app}/download/{kind}"


APPS = [
    {
        "slug": "tagwell",
        "name": "Tagwell",
        "kind": "MP3 tag editor",
        "where": "macOS",
        "lang": "Swift",
        "repo": "SherinBloemendaal/tagwell",
        "title": "Tagwell: MP3 tags, nothing else.",
        "lead": "A small, native Mac app for editing the tags of one MP3 or hundreds at once. "
        "It writes only the fields you change; the audio and the rest of the tag stay exactly as they were.",
        "primary": ("Download for Mac", mac("tagwell")),
        "install": "tagwell",
        # Screens of the app itself, with invented artists and plain covers. Captured at 1240 by 780 on a
        # screen without Retina, so they are shown at their saved size.
        "shot_scale": 1,
        "shots": [
            ("editor.png", "The Tagwell window: artist folders on the left, the list of MP3 files in the middle, and the tags and cover art of the selected file on the right.",
             "One file: its tags and cover art, with the artist folders on the left."),
            ("bulk-edit.png", "The Tagwell window with four files selected: the tags and cover art they share on the right, with buttons to number the tracks and to use file names as titles.",
             "Several files: set what they share once, number the tracks, or name the files after their tags."),
        ],
        "points": [
            ("Only what you changed is written.", "MusicBrainz IDs, iTunes data, lyrics and ratings stay byte for byte, and the tag keeps its ID3 version."),
            ("Bulk edit.", "Select a hundred files and set the artist, album, year or cover art once. Number tracks or turn file names into titles in one click."),
            ("Artist folders.", "Drag files onto an artist in the sidebar to set their artist. Saved artists come back as suggestions, so a name is spelled the same everywhere."),
            ("Cover art from YouTube.", "Search for the track and pick a thumbnail, or let Tagwell find the video in a yt-dlp file name. Cropped to a square by default."),
            ("Rename on save, if you want.", "Files can take the name Artist - Title. An existing file is never overwritten."),
            ("Safe saves.", "Files are written in the background with a progress window, next to the original and swapped in, so a failed save never leaves a broken MP3."),
        ],
        "downloads": [
            ("Mac, Apple Silicon and Intel", "Tagwell for Mac (.dmg)", mac("tagwell")),
            ("The app on its own", "Tagwell.zip", release("SherinBloemendaal/tagwell", "Tagwell.zip")),
            ("Checksums", "SHA256SUMS", release("SherinBloemendaal/tagwell", "SHA256SUMS")),
        ],
        "facts": [
            ("Needs", "macOS 26 or later"),
            ("Runs on", "Apple Silicon and Intel"),
            ("Written in", "Swift and SwiftUI"),
            ("Licence", "MIT"),
        ],
    },
    {
        "slug": "moire",
        "name": "Moire",
        "kind": "Compare text, files and folders",
        "where": "macOS",
        "lang": "Swift",
        "repo": "SherinBloemendaal/moire",
        "title": "Moire shows what changed.",
        "lead": "A native Mac app for comparing text, files and folders. Lines line up across both sides, "
        "and the exact words that changed are marked.",
        "primary": ("Download for Mac", mac("moire")),
        "install": "moire",
        # Screens of the app itself, with invented files (a small billing project in two versions).
        "shots": [
            ("text.png", "Moire comparing two versions of a Swift file side by side, with the changed words marked and the change map beside the scroll bar.",
             "Text: changed lines side by side, the changed words marked."),
            ("folders.png", "Moire comparing two release folders, listing which files differ, which exist on one side only and which are identical.",
             "Folders: every file compared by its contents."),
            ("merge.png", "Moire merging two edited copies of a settings file against their common ancestor, with one conflict left to resolve.",
             "Merge: changes that do not clash are merged, conflicts wait for your choice."),
        ],
        "points": [
            ("Side by side or unified.", "Changed lines sit next to their new version, with the changed words marked."),
            ("Copy changes across.", "Take a change from either side; saving keeps the file's own encoding and line endings."),
            ("Jump between changes", "with the keyboard, or click a mark in the change map beside the scroll bar."),
            ("Paste or type.", "No files needed: paste two snippets and the comparison updates as you type."),
            ("Compare folders.", "Every file in both folders is compared by its contents; double-click one to see what changed."),
            ("Fast on big files.", "Myers' algorithm in linear space, the idea behind git diff, off the main thread."),
        ],
        "downloads": [
            ("Mac, Apple Silicon and Intel", "Moire for Mac (.dmg)", mac("moire")),
            ("The app on its own", "Moire.zip", release("SherinBloemendaal/moire", "Moire.zip")),
            ("Checksums", "SHA256SUMS", release("SherinBloemendaal/moire", "SHA256SUMS")),
        ],
        "facts": [
            ("Needs", "macOS 26 or later"),
            ("Runs on", "Apple Silicon and Intel"),
            ("Written in", "Swift and SwiftUI"),
            ("Licence", "MIT"),
        ],
    },
    {
        "slug": "varve",
        "name": "Varve",
        "kind": "Database manager",
        "where": "macOS, Windows, Linux",
        "lang": "Rust, Vue",
        "repo": "getvarve/varve",
        "site": "https://getvarve.com",
        "title": "Varve: calm database work.",
        "lead": "One desktop app for PostgreSQL, MySQL, MariaDB and Redis, careful around production: "
        "environment tags, read-only connections and a plan to review before every change.",
        "primary": ("See the downloads", "#downloads"),
        "install": "varve",
        # Screens of the app itself, with invented data (a kitchen shop in a local PostgreSQL). Captured at
        # 1440 by 900 on a screen without Retina, so they are shown at their saved size.
        "shot_scale": 1,
        "shots": [
            ("table.png", "Varve with the orders table open: the connection tree on the left, the rows in a grid and one row in the record view.",
             "Tables: browse and edit rows, with the record view beside the grid."),
            ("query.png", "A query tab in Varve: a SELECT statement in the editor and its fifteen result rows below.",
             "Queries: write a statement and read the result under it."),
            ("plan.png", "The dialog Varve shows before saving a table change: the ALTER TABLE statement and a warning about the lock it takes.",
             "Structure: every change shows its SQL and its locks before it runs."),
        ],
        "points": [
            ("Every engine, fully.", "Materialized views, partitions, events, system-versioned tables and Redis streams, each in its own place."),
            ("Safe around production.", "Environment tags, read-only connections, a plan before every structure change and a confirmation before destructive statements."),
            ("Quiet by design.", "A dense, calm interface where colour only means something: production is red, and nothing else is."),
            ("Secrets stay local.", "Passwords and SSH passphrases live in your system keychain; your queries only travel to your own servers."),
            ("Fast where it counts.", "A Rust core with native drivers, cancellable queries and a grid that stays smooth on large results."),
        ],
        "downloads": [
            ("Mac, Apple Silicon", "Varve for Mac, Apple Silicon (.dmg)", mac("varve", "mac-arm64")),
            ("Mac, Intel", "Varve for Mac, Intel (.dmg)", mac("varve", "mac-x64")),
            ("Windows installer", "varve-windows-x64-setup.exe", release("getvarve/varve", "varve-windows-x64-setup.exe")),
            ("Windows, for administrators", "varve-windows-x64.msi", release("getvarve/varve", "varve-windows-x64.msi")),
            ("Linux x64, AppImage", "varve-linux-x64.AppImage", release("getvarve/varve", "varve-linux-x64.AppImage")),
            ("Linux x64, Debian and Ubuntu", "varve-linux-x64.deb", release("getvarve/varve", "varve-linux-x64.deb")),
            ("Linux arm64, AppImage", "varve-linux-arm64.AppImage", release("getvarve/varve", "varve-linux-arm64.AppImage")),
            ("Linux arm64, Debian and Ubuntu", "varve-linux-arm64.deb", release("getvarve/varve", "varve-linux-arm64.deb")),
        ],
        "facts": [
            ("Runs on", "macOS, Windows and Linux"),
            ("Linux needs", "glibc 2.35 or newer (Ubuntu 22.04, Debian 12, Fedora 36)"),
            ("Written in", "Rust, with a Vue interface"),
            ("Licence", "AGPL-3.0"),
        ],
    },
    {
        "slug": "chatkeep",
        "name": "Chatkeep",
        "kind": "Keeps AI chats with moved projects",
        "where": "Command line",
        "lang": "Rust",
        "repo": "SherinBloemendaal/chatkeep",
        "title": "Chatkeep: your chats move along.",
        "lead": "A command-line tool for Cursor and Claude Code. Move or rename a project folder, "
        "and its chat history comes along to the new place.",
        "primary": ("Install", "#install"),
        "install": "chatkeep",
        # Screens of the Mac app, with invented projects, chats and accounts.
        "shot_scale": 1,
        "shots": [
            ("projects.png", "Chatkeep for Mac listing projects with their Cursor and Claude Code chats, with the chats of one project shown beside the list.",
             "Projects: every folder with its Cursor and Claude Code chats."),
            ("chats.png", "Chatkeep for Mac listing the chats of the Claude desktop app across three accounts, most in sync and one waiting for a decision.",
             "Chats: the same chats in each account of the Claude desktop app."),
            ("stats.png", "Chatkeep for Mac showing counts of projects, sessions and tokens, with a chart of sessions per month.",
             "Stats: projects, sessions and tokens at a glance."),
        ],
        "points": [
            ("Chats follow the folder.", "chatkeep mv rewrites the local references, so the history reattaches at the new path."),
            ("One command, both tools.", "List, move, copy, split, combine, export and import chats for Cursor and Claude Code alike."),
            ("Safe writes.", "It refuses while the tool still uses the chats, keeps an undo journal, and -n previews first."),
            ("Queue for later.", "A command that has to wait goes into a queue that runs once the tool is closed."),
            ("Local only.", "It never contacts the servers of Cursor or Anthropic."),
        ],
        "downloads": [
            ("Mac app, Apple Silicon and Intel", "Chatkeep for Mac (.dmg)", mac("chatkeep")),
            ("Command line, Mac, Apple Silicon", "chatkeep-aarch64-apple-darwin.tar.gz", release("SherinBloemendaal/chatkeep", "chatkeep-aarch64-apple-darwin.tar.gz")),
            ("Command line, Mac, Intel", "chatkeep-x86_64-apple-darwin.tar.gz", release("SherinBloemendaal/chatkeep", "chatkeep-x86_64-apple-darwin.tar.gz")),
            ("Linux x64", "chatkeep-x86_64-unknown-linux-gnu.tar.gz", release("SherinBloemendaal/chatkeep", "chatkeep-x86_64-unknown-linux-gnu.tar.gz")),
            ("Linux arm64", "chatkeep-aarch64-unknown-linux-gnu.tar.gz", release("SherinBloemendaal/chatkeep", "chatkeep-aarch64-unknown-linux-gnu.tar.gz")),
            ("Windows x64", "chatkeep-x86_64-pc-windows-msvc.zip", release("SherinBloemendaal/chatkeep", "chatkeep-x86_64-pc-windows-msvc.zip")),
        ],
        "facts": [
            ("Runs on", "macOS, Linux and Windows"),
            ("Needs", "macOS 26 or later for the Mac app"),
            ("Works with", "Cursor and Claude Code"),
            ("Written in", "Rust"),
            ("Licence", "MIT"),
        ],
    },
    {
        "slug": "hando",
        "name": "hando",
        "kind": "One address for all your MCP servers",
        "where": "Command line, server",
        "lang": "Rust",
        "repo": "SherinBloemendaal/hando",
        "title": "hando: connect your AI to every MCP server, at one address.",
        "lead": "An open source MCP proxy. Add your MCP servers once; Claude Code, Cursor and every other app "
        "that speaks MCP get all their tools at one address, and hando signs in for them.",
        "primary": ("Install", "#install"),
        "install": "hando",
        "points": [
            ("One address, every tool.", "Each MCP server is added once. Every app that has the address gets all of their tools."),
            ("hando signs in, not each app.", "In the browser, or with a key you give it. Sign-ins are renewed by themselves and kept in the Keychain on a Mac."),
            ("You choose what is handed on.", "Switch a whole server off, or only the tools you do not want an AI to use."),
            ("Your AI can set it up.", "Turn management on and say: put my MCP servers in hando, each one once. It can add and change, never remove, and no secret passes through it."),
            ("A log of every call.", "Which app used which tool, when, and whether it worked. Never what a tool was given or what it answered."),
            ("On a server of your own.", "Run it once in Docker for your laptop, your phone and your agents in the cloud: HTTPS, a key for each app, and web pages behind a password."),
        ],
        "downloads": [
            ("Mac, Apple Silicon", "hando-aarch64-apple-darwin.tar.gz", release("SherinBloemendaal/hando", "hando-aarch64-apple-darwin.tar.gz")),
            ("Mac, Intel", "hando-x86_64-apple-darwin.tar.gz", release("SherinBloemendaal/hando", "hando-x86_64-apple-darwin.tar.gz")),
            ("Linux x64", "hando-x86_64-unknown-linux-gnu.tar.gz", release("SherinBloemendaal/hando", "hando-x86_64-unknown-linux-gnu.tar.gz")),
            ("Linux arm64", "hando-aarch64-unknown-linux-gnu.tar.gz", release("SherinBloemendaal/hando", "hando-aarch64-unknown-linux-gnu.tar.gz")),
            ("Checksums", "SHA256SUMS", release("SherinBloemendaal/hando", "SHA256SUMS")),
        ],
        "facts": [
            ("Runs on", "macOS and Linux, or in Docker"),
            ("Works with", "Claude Code, Cursor and other MCP clients"),
            ("Written in", "Rust"),
            ("Licence", "MIT"),
        ],
    },
    {
        "slug": "shellops",
        "name": "ShellOps",
        "kind": "Docker Compose and PHP from the shell",
        "where": "Command line",
        "lang": "Rust",
        "repo": "SherinBloemendaal/shellops-cli",
        "title": "ShellOps: Compose from the shell.",
        "lead": "so finds the project's git root, loads its .env, and turns Docker Compose, PHP tooling, "
        "database resets and releases into one short command each.",
        "primary": ("Source on GitHub", "https://github.com/SherinBloemendaal/shellops-cli"),
        "unreleased": "The first release is not published yet. The install command appears here as soon as it is.",
        "points": [
            ("Knows your project.", "It finds the git root, loads .env, and picks dev or prod from APP_ENV."),
            ("One short command per chore.", "Compose, image builds, PHP tooling, database resets and caches."),
            ("Guarded releases.", "so release requires HEAD to match origin, pushes branch and tag together, and drafts the release notes."),
            ("Signed aliases.", "Shared shortcuts are signed with your SSH key and only run for others once they trust them."),
            ("Verified updates.", "so update checks SHA256SUMS before it replaces the binary."),
        ],
        "facts": [
            ("Runs on", "macOS and Linux"),
            ("For", "projects with a compose.yml at the git root"),
            ("Written in", "Rust"),
            ("Status", "Not released yet"),
        ],
    },
    {
        "slug": "tresso",
        "name": "Tresso",
        "kind": "Email client: do, hand over, know",
        "where": "Web, desktop, mobile",
        "lang": "TypeScript, PHP, Go",
        "repo": "gettresso/tresso",
        "site": "https://gettresso.com",
        "title": "Tresso: do, hand over or know.",
        "lead": "An email client built around one idea: every email is something to do, to hand over, "
        "or to know. Open source and self-hostable, for the web, the desktop and your phone.",
        "primary": ("See the downloads", "#downloads"),
        "install": "tresso",
        "points": [
            ("Do.", "The email becomes a todo, linked to it, with a due date when there is one. Complete the todo and the email archives itself."),
            ("Hand over.", "It goes to someone else with a note and a due date, and waits in Waiting on until they finish it."),
            ("Know.", "It lands in the daily brief, cleared with one click on Noted."),
            ("One inbox for every account,", "grouped into smart inboxes for todos, notifications, newsletters and invitations, plus your own."),
            ("Triage mode.", "One email at a time, settled with D, H or K."),
            ("Everywhere.", "Web, desktop and mobile, with notifications only for mail that needs you."),
        ],
        "downloads": [
            ("Mac, Apple Silicon and Intel", "Tresso for Mac (.dmg)", mac("tresso")),
            ("Windows installer", "tresso-windows-x64-setup.exe", release("gettresso/tresso", "tresso-windows-x64-setup.exe")),
            ("Windows, for administrators", "tresso-windows-x64.msi", release("gettresso/tresso", "tresso-windows-x64.msi")),
            ("Linux x64, AppImage", "tresso-linux-x86_64.AppImage", release("gettresso/tresso", "tresso-linux-x86_64.AppImage")),
            ("Linux x64, Debian and Ubuntu", "tresso-linux-x86_64.deb", release("gettresso/tresso", "tresso-linux-x86_64.deb")),
            ("Linux arm64, AppImage", "tresso-linux-aarch64.AppImage", release("gettresso/tresso", "tresso-linux-aarch64.AppImage")),
            ("Linux arm64, Debian and Ubuntu", "tresso-linux-aarch64.deb", release("gettresso/tresso", "tresso-linux-aarch64.deb")),
            ("Checksums", "SHA256SUMS", release("gettresso/tresso", "SHA256SUMS")),
        ],
        "facts": [
            ("Runs on", "Web, desktop (Tauri) and mobile (Expo)"),
            ("Desktop app for", "macOS, Windows and Linux"),
            ("Hosting", "Self-hostable with Docker"),
            ("Licence", "AGPL-3.0"),
            ("Status", "Early: the first releases are out, the mobile app is not yet"),
        ],
    },
    {
        "slug": "eb-mcp",
        "name": "EB MCP",
        "kind": "e-Boekhouden for AI clients",
        "where": "macOS, Windows",
        "lang": "Rust, TypeScript",
        "title": "EB MCP: your bookkeeping, readable for AI.",
        "repo": "SherinBloemendaal/eboekhouden-mcp",
        "lead": "A menu-bar app that signs in to the Dutch bookkeeping app e-Boekhouden.nl and lets Claude, Cursor and other AI clients "
        "work with your administration through a local MCP server. Read only, unless you turn writing on for an account.",
        "primary": ("Download for Mac", mac("eb-mcp")),
        "notice": "An unofficial tool, not made by or affiliated with e-Boekhouden.nl.",
        # Screens of the app itself, filled with invented companies and amounts (the app's demo entry, demo.html).
        "shots": [
            ("accounts.png", "The Accounts window of EB MCP with four administrations and what AI clients may do in each.",
             "Accounts: each administration, and how far AI clients may go in it."),
            ("akkoord.png", "The Akkoord window of EB MCP showing a booking an AI client proposed, waiting for approval.",
             "Approval: a change an AI client proposes waits here until you approve it."),
            ("verzoeken.png", "The request log of EB MCP listing AI tool calls and the e-Boekhouden calls one of them caused.",
             "Request log: every AI question next to the e-Boekhouden calls it caused."),
            ("panel.png", "The menu-bar panel of EB MCP with the accounts and the state of the server.",
             "Menu bar: the accounts and the server at a glance."),
        ],
        "points": [
            ("Signs in out of sight.", "You add an account once, with the password in 1Password or your system's password store. EB MCP fills e-Boekhouden's own login page in the background. Accounts with two-step verification are not supported yet."),
            ("Read only, until you say otherwise.", "Tools for relations, entries, invoices, quotes, subscriptions, products, hours, the ledger, fixed assets, VAT returns and the digital archive. Writing is off for every account until you turn it on, per account: with your approval for each change, or without. Deleting, e-mailing and anything else that cannot be undone always asks. It never files or pays a VAT return."),
            ("Local and locked down.", "The server listens on 127.0.0.1 only, behind a token, and refuses any website. Sessions live in memory and end when you quit."),
            ("See every call.", "A request log shows each AI question next to the e-Boekhouden calls it caused, with cookies and tokens masked, and a dashboard of the traffic."),
            ("One click to connect.", "Writes the entry into Claude's or Cursor's config after you saw exactly what changes, with a backup first."),
        ],
        "facts": [
            ("Runs on", "macOS (menu bar) and Windows (system tray)"),
            ("Works with", "e-Boekhouden.nl, Claude, Cursor and other MCP clients"),
            ("Written in", "Rust (Tauri) and TypeScript"),
        ],
        "downloads": [
            ("Mac, Apple Silicon and Intel", "EB MCP for Mac (.dmg)", mac("eb-mcp")),
            ("Windows installer", "eb-mcp-windows-x64-setup.exe", release("SherinBloemendaal/eboekhouden-mcp", "eb-mcp-windows-x64-setup.exe")),
            ("Windows, for administrators", "eb-mcp-windows-x64.msi", release("SherinBloemendaal/eboekhouden-mcp", "eb-mcp-windows-x64.msi")),
            ("Checksums", "SHA256SUMS", release("SherinBloemendaal/eboekhouden-mcp", "SHA256SUMS")),
        ],
    },
    {
        "slug": "winnow",
        "name": "Winnow",
        "kind": "App uninstaller",
        "where": "macOS",
        "lang": "Swift",
        "repo": "SherinBloemendaal/winnow",
        "title": "Winnow: remove an app, and what it left behind.",
        "lead": "A small, native Mac app that removes an app together with the files it spread over your Library. "
        "You see every part before anything moves, and everything goes to the Trash, so you can put it back.",
        "primary": ("Download for Mac", mac("winnow")),
        "install": "winnow",
        # Screens of the app on a real Mac, made with Winnow 0.2.5.
        "shots": [
            ("overview.png", "Winnow listing the installed apps by size, with when each was last used, the sidebar with its lists and the disk, and the drop zone.",
             "All your apps by size, with when you last used them."),
            ("detail.png", "Winnow showing the app Arc and the six parts it found in the Library, each with its place and size, ready to move to the Trash.",
             "Every part of an app, before anything moves."),
        ],
        "points": [
            ("See what goes.", "For each app Winnow lists the app itself and its data, caches, logs, preferences and background items, with the size of each. Untick what you want to keep."),
            ("Nothing is deleted.", "Everything moves to the Trash. Put a removal back from the history for as long as the Trash holds it."),
            ("Careful matching.", "Files are matched on the app's own identifier, never on a loose name. Parts of macOS, running apps and apps you protect are refused."),
            ("Apps that run in the background.", "An app whose background service keeps running, such as Microsoft Teams, can be removed: Winnow stops its own services right before the app moves."),
            ("Apps that belong to the system.", "Apps put there by an installer or the App Store go to the Trash through Finder, after macOS asks for an administrator password. Winnow never sees it."),
            ("Leftovers.", "Lists what is left of apps you removed with Winnow, such as a part you chose to keep, so you can clear it later."),
            ("Find what to remove.", "Sort by size or last use, or look at the large apps and the ones you have not opened for a long time."),
            ("English and Dutch.", "The app follows the language of macOS."),
        ],
        "downloads": [
            ("Mac, Apple Silicon and Intel", "Winnow for Mac (.dmg)", mac("winnow")),
            ("The app on its own", "Winnow.zip", release("SherinBloemendaal/winnow", "Winnow.zip")),
            ("Checksums", "SHA256SUMS", release("SherinBloemendaal/winnow", "SHA256SUMS")),
        ],
        "facts": [
            ("Needs", "macOS 26 or later"),
            ("Runs on", "Apple Silicon and Intel"),
            ("Written in", "Swift and SwiftUI"),
            ("Licence", "MIT"),
        ],
    },
    {
        "slug": "seine",
        "name": "Seine",
        "kind": "LAN scanner",
        "where": "macOS",
        "lang": "Swift",
        "repo": "SherinBloemendaal/seine",
        "title": "Seine: see every device on your network.",
        "lead": "A small, native Mac app that finds every device on your network and tells you what it is. "
        "It remembers what it found, marks what is new, and lets you ping, scan and wake a device from its details.",
        "primary": ("Download for Mac", mac("seine")),
        # Screens of the app itself, with an invented home network.
        "shots": [
            ("devices.png", "The Seine window: a list of fifteen devices with their name, IP address, MAC address, manufacturer and response time.",
             "Devices: everything on the network, with what is new marked."),
            ("details.png", "The details of one device in a pane over the list: its addresses, model, services and open ports, with buttons to ping it and scan its ports.",
             "Details: what a device is, and the tools to look closer."),
        ],
        "install": "seine",
        "points": [
            ("Every device, in seconds.", "Seine asks every address of your network at once and lists what answers, with its name, IP address, MAC address, manufacturer and response time."),
            ("It knows what it found.", "A router, a Mac, a phone, a TV, a speaker, a printer or a NAS: Seine works out the kind from the name, the services a device offers and what it says about itself."),
            ("It remembers.", "A device that is switched off stays in the list with the name you gave it. A device that was never seen before is marked as new."),
            ("Look closer.", "Click a device to ping it, scan its ports, trace the route to it, open its web page or wake it with Wake-on-LAN."),
            ("Notifications.", "For a new device on the network, and per device when it goes offline, comes online or changes its IP address."),
            ("Stays on your Mac.", "What Seine finds is kept on your Mac. There is no account and nothing is measured."),
            ("English and Dutch.", "The app follows the language of macOS."),
        ],
        "downloads": [
            ("Mac, Apple Silicon and Intel", "Seine for Mac (.dmg)", mac("seine")),
            ("The app on its own", "Seine.zip", release("SherinBloemendaal/seine", "Seine.zip")),
            ("Checksums", "SHA256SUMS", release("SherinBloemendaal/seine", "SHA256SUMS")),
        ],
        "facts": [
            ("Needs", "macOS 26 or later"),
            ("Runs on", "Apple Silicon and Intel"),
            ("Written in", "Swift and SwiftUI"),
            ("Licence", "MIT"),
        ],
    },
    {
        "slug": "wii-disc-drawer",
        "name": "Wii Disc Drawer",
        "kind": "Wii and GameCube games on USB",
        "where": "macOS",
        "lang": "Swift, Rust",
        "repo": "SherinBloemendaal/wii-disc-drawer",
        "title": "Wii Disc Drawer: your discs, ready for your loader.",
        "lead": "A Mac app and a command line tool that put copies of your own Wii and GameCube discs on a USB drive the way USB Loader GX, WiiFlow and Nintendont read them. "
        "Drag a game onto your drive: it is converted, written, checked and shown with its cover. Nothing is ever overwritten.",
        "primary": ("Download for Mac", mac("wii-disc-drawer")),
        "install": "wii-disc-drawer",
        # Screens of the Mac app with a test drive and a test source folder.
        "shot_scale": 1,
        "shots": [
            ("library.png", "Wii Disc Drawer for Mac showing a drive with four Wii games as covers, and how much of the drive is used.",
             "Library: the games on your drive, with their covers."),
            ("source-folder.png", "Wii Disc Drawer for Mac comparing a folder on the Mac with the drive: one game is not on the drive yet and is picked to add, one is only on the drive, three are on both.",
             "Source folder: what is missing from the drive, ready to add."),
        ],
        "points": [
            ("Your drive, with covers.", "Plug in the USB drive or SD card of your Wii and the app shows its games with their covers from GameTDB. Drop disc images on it to add them, with progress per game."),
            ("Your source folder.", "Choose the folder on your Mac with your disc images, and the app shows which games are not on the drive yet, in the same revision. Add them in one go."),
            ("Every format, both ways.", "ISO, WBFS, RVZ, WIA, CISO and GCZ: from any of them to any other."),
            ("The layout your loader reads.", "Wii games go to wbfs/Title [ID6]/, split into 4 GiB parts for FAT32. GameCube games go to games/ for Nintendont."),
            ("Checked after every write.", "Each game is read back before it counts, and work moves into place only once it passed. Stop with Ctrl-C and nothing is left behind."),
            ("Your Wii's region.", "Set your console's region once, and a game from another region is refused unless you say otherwise."),
            ("WBFS partitions too.", "Read, add to, format and repair a drive with a WBFS partition, or move its games to FAT32."),
            ("Titles, covers, homebrew and cheats.", "Full titles and covers from GameTDB, apps from the Open Shop Channel, Wiiload, and cheat codes for USB Loader GX."),
            ("For your own discs.", "Wii Disc Drawer works with copies of discs you own. It does not download games."),
        ],
        "downloads": [
            ("Mac, Apple Silicon and Intel", "Wii Disc Drawer for Mac (.dmg)", mac("wii-disc-drawer")),
            ("The app on its own", "WiiDiscDrawer.zip", release("SherinBloemendaal/wii-disc-drawer", "WiiDiscDrawer.zip")),
            ("Command line, Mac, Apple Silicon and Intel", "drawer-macos.tar.gz", release("SherinBloemendaal/wii-disc-drawer", "drawer-macos.tar.gz")),
            ("Checksums", "SHA256SUMS", release("SherinBloemendaal/wii-disc-drawer", "SHA256SUMS")),
        ],
        "facts": [
            ("Needs", "macOS 26 or later for the app"),
            ("Runs on", "Apple Silicon and Intel"),
            ("Signed", "Developer ID, notarized by Apple"),
            ("Written in", "Swift and SwiftUI, on a core in Rust"),
            ("Licence", "MIT"),
        ],
    },
    {
        "slug": "webra",
        "name": "WebRA",
        "kind": "Real-time strategy in the browser",
        "where": "Browser",
        "lang": "Rust, WebAssembly",
        "title": "WebRA: strategy in a browser tab.",
        "lead": "A strategy game inspired by Command & Conquer: Red Alert and the open-source OpenRA engine, "
        "written in Rust and WebAssembly with WebGPU graphics. Nothing to install.",
        "primary": ("Play at webra.sherin.dev", "https://webra.sherin.dev/"),
        "points": [
            ("Campaign.", "The Allied and Soviet missions with their maps, rules and scripts."),
            ("Skirmish for 2 to 8 players,", "free for all or in teams, against AI that plays OpenRA's own bots."),
            ("Online multiplayer.", "Host a public or private game, with spectators, reconnecting and rematches."),
            ("Replays,", "recorded for every game and kept in your account."),
            ("Map editor,", "in the browser and on phones, and OpenRA maps can be imported."),
        ],
        "facts": [
            ("Plays in", "A browser with WebGPU"),
            ("Account", "Needed to play"),
            ("Written in", "Rust and WebAssembly"),
            ("Source", "Not public yet"),
        ],
    },
]

INSTALL_APPS = ["tagwell", "moire", "varve", "chatkeep", "tresso", "winnow", "seine", "wii-disc-drawer"]
INSTALL_COMMANDS = {
    "tagwell": ("curl -fsSL https://sherin.dev/tagwell/install.sh | bash", None),
    "moire": ("curl -fsSL https://sherin.dev/moire/install.sh | bash", None),
    "varve": ("curl -fsSL https://sherin.dev/varve/install.sh | bash", 'powershell -c "irm https://sherin.dev/varve/install.ps1|iex"'),
    "chatkeep": ("curl -fsSL https://sherin.dev/chatkeep/install.sh | bash", 'powershell -c "irm https://sherin.dev/chatkeep/install.ps1|iex"'),
    "hando": ("curl -fsSL https://sherin.dev/hando/install.sh | bash", None),
    "tresso": ("curl -fsSL https://sherin.dev/tresso/install.sh | bash", 'powershell -c "irm https://sherin.dev/tresso/install.ps1|iex"'),
    "winnow": ("curl -fsSL https://sherin.dev/winnow/install.sh | bash", None),
    "seine": ("curl -fsSL https://sherin.dev/seine/install.sh | bash", None),
    "wii-disc-drawer": ("curl -fsSL https://sherin.dev/wii-disc-drawer/install.sh | bash", None),
}
# What each installer prints on a Mac, step by step (see the app's install.sh).
INSTALL_STEPS = {
    "tagwell": [("Download", "Tagwell.zip"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "/Applications/Tagwell.app")],
    "moire": [("Download", "Moire.zip"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "/Applications/Moire.app")],
    "varve": [("Download", "varve-macos-arm64.app.tar.gz"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "/Applications/Varve.app")],
    "chatkeep": [("Download", "chatkeep-aarch64-apple-darwin.tar.gz"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "~/.chatkeep/bin/chatkeep")],
    "hando": [("Download", "hando-aarch64-apple-darwin.tar.gz"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "~/.hando/bin/hando")],
    "tresso": [("Download", "tresso-macos-universal.app.tar.gz"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "/Applications/Tresso.app")],
    "winnow": [("Download", "Winnow.zip"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "/Applications/Winnow.app")],
    "seine": [("Download", "Seine.zip"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "/Applications/Seine.app")],
    "wii-disc-drawer": [("Download", "drawer-macos.tar.gz"), ("Checksum", "SHA-256 matches SHA256SUMS"), ("Installed", "/usr/local/bin/drawer")],
}
INSTALL_NOTES = {
    "tagwell": 'Installs Tagwell.app for macOS 26 or later. <a href="/tagwell/">About Tagwell</a>',
    "moire": 'Installs Moire.app for macOS 26 or later. <a href="/moire/">About Moire</a>',
    "varve": 'macOS and Linux above, Windows below. <a href="/varve/">About Varve</a>',
    "chatkeep": 'macOS and Linux above, Windows below. <a href="/chatkeep/">About Chatkeep</a>',
    "hando": 'For macOS and Linux. <a href="/hando/">About hando</a>',
    "tresso": 'The desktop app: macOS and Linux above, Windows below. <a href="/tresso/">About Tresso</a>',
    "winnow": 'Installs Winnow.app for macOS 26 or later. <a href="/winnow/">About Winnow</a>',
    "seine": 'Installs Seine.app for macOS 26 or later. <a href="/seine/">About Seine</a>',
    "wii-disc-drawer": 'Installs the drawer command for macOS. The app is the DMG. <a href="/wii-disc-drawer/">About Wii Disc Drawer</a>',
}

def e(text: str) -> str:
    return escape(text, quote=True)


def asset(name: str) -> str:
    # The file's hash in the URL, so a changed stylesheet or script is never taken from an old cache.
    digest = hashlib.sha256((SITE / "assets" / name).read_bytes()).hexdigest()[:10]
    return f"/assets/{name}?v={digest}"


DOWNLOAD_ICON = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>'
)


def page(
    title: str,
    description: str,
    path: str,
    body: str,
    crumb: str = "",
    links: list[tuple[str, str]] | None = None,
    back: bool = False,
) -> str:
    links = links or [("apps", "/#apps"), ("install", "/#install"), ("github", GITHUB)]
    items = "\n".join(f'    <a href="{e(href)}">{e(text)}</a>' for text, href in links)
    trail = f'<span class="crumb"><span aria-hidden="true"> / </span>{e(crumb)}</span>' if crumb else ""
    start = '<a href="/">← all apps</a>' if back else "<span>Sherin Bloemendaal</span>"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="https://sherin.dev{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="https://sherin.dev{path}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#fbfbf9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111214" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/ibm-plex-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/ibm-plex-mono-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('site.css')}">
<script src="{asset('site.js')}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap">
<header class="top">
  <p class="brand"><a href="/"><span class="accent">~/</span>sherin.dev</a>{trail}</p>
  <nav aria-label="Site">
{items}
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  {start}
  <span>© {YEAR} · no cookies, no tracking · <a href="{GITHUB}">github.com/SherinBloemendaal</a></span>
</footer>
</div>
</body>
</html>
"""


def prompt(text: str) -> str:
    # site.js types the line out once; without it the line is simply there.
    return (
        f'<p class="prompt"><span class="sr-only">{e(text)}</span>'
        f'<span aria-hidden="true"><span data-type>{e(text)}</span><span class="cursor">▍</span></span></p>'
    )


def label(text: str, ident: str) -> str:
    return f'<h2 class="label" id="{ident}"><span aria-hidden="true">## </span>{e(text)}</h2>'


def command(kind: str, text: str, ps1: str, hidden: bool = False) -> str:
    return (
        f'<div class="cmd{" sub" if kind == "windows" else ""}" data-command="{kind}"{" hidden" if hidden else ""}>'
        f'<code><span class="ps1" aria-hidden="true">{e(ps1)}</span><span class="text">{e(text)}</span></code>'
        '<button class="copy" type="button" hidden><span>copy</span></button></div>'
    )


def output(app: str) -> str:
    # What the installer prints on a Mac, replayed line by line by site.js.
    lines = "\n".join(
        f'    <li class="line"><span class="mark" aria-hidden="true">{"→" if k == "Download" else "✓"}</span>'
        f'<span class="key">{e(k.lower())}</span><span>{e(v)}</span></li>'
        for k, v in INSTALL_STEPS[app]
    )
    return f'<ol class="out" aria-label="What the installer prints on a Mac" data-reveal>\n{lines}\n  </ol>'


def installer(apps: list[str], selected: str, on_app_page: bool = False) -> str:
    # The commands live on the buttons, so the script and the pages share one source.
    buttons = "".join(
        f'<button type="button" data-app="{a}" data-shell="{e(INSTALL_COMMANDS[a][0])}" data-windows="{e(INSTALL_COMMANDS[a][1] or "")}" '
        f'data-note="{e(INSTALL_NOTES[a])}" aria-pressed="{str(a == selected).lower()}">{a}</button>'
        for a in apps
    )
    shell, windows = INSTALL_COMMANDS[selected]
    tabs = f'<div class="tabs" role="group" aria-label="App to install">{buttons}</div>' if len(apps) > 1 else ""
    windows_row = command("windows", windows or "", "PS> ", hidden=not windows) if any(INSTALL_COMMANDS[a][1] for a in apps) else ""
    if on_app_page:
        after = f'{output(selected)}\n  <p class="note">{INSTALL_NOTES[selected].split(" <a ")[0]}</p>'
    else:
        after = f'<p class="note">Checks the SHA-256 against SHA256SUMS before it installs. <span data-install-note>{INSTALL_NOTES[selected]}</span></p>'
    return f"""<div class="panel" data-installer>
  {tabs}
  {command("shell", shell, "$ ")}
  {windows_row}
  {after}
</div>"""


def status(a: dict) -> str:
    if a.get("unreleased"):
        return '<span class="status off">not yet</span>'
    if a["slug"] == "webra":
        return '<span class="status">playable</span>'
    # site.js swaps in the latest release tag from GitHub.
    return f'<span class="status" data-version="{a["repo"]}">released</span>'


def app_row(a: dict) -> str:
    return f"""      <tr>
        <th scope="row"><a href="/{a['slug']}/">{a['slug']}</a></th>
        <td>{e(a['kind'])}</td>
        <td class="dim">{e(a['where'])}</td>
        <td class="dim">{e(a['lang'])}</td>
        <td class="end">{status(a)}</td>
      </tr>"""


def home() -> str:
    rows = "\n".join(app_row(a) for a in APPS)
    body = f"""<section class="hero">
  {prompt("# sherin bloemendaal")}
  <h1>Small tools I build, with the source, the downloads and a one-line install.</h1>
  <p class="lead">I am a programmer. These are my own apps: native Mac apps in Swift, command-line tools in Rust, and desktop apps for every platform.</p>
</section>

<section class="block" id="install" aria-labelledby="install-title">
  {label("install", "install-title")}
  {installer(INSTALL_APPS, "tagwell")}
</section>

<section class="block" id="apps" aria-labelledby="apps-title">
  {label("apps", "apps-title")}
  <div class="scroll" tabindex="0" role="region" aria-labelledby="apps-title" data-reveal>
  <table class="apps">
    <thead>
      <tr><th scope="col">name</th><th scope="col">what it is</th><th scope="col">runs on</th><th scope="col">written in</th><th scope="col" class="end">status</th></tr>
    </thead>
    <tbody>
{rows}
    </tbody>
  </table>
  </div>
</section>"""
    return page(
        "Sherin Bloemendaal: apps",
        "Apps by Sherin Bloemendaal: Tagwell, Moire, Varve, Chatkeep, ShellOps, Tresso, EB MCP, Winnow, Seine, Wii Disc Drawer and WebRA, with downloads and one-line installs.",
        "/",
        body,
    )


def png_size(path: Path) -> tuple[int, int]:
    # Width and height from the PNG header, so the page reserves the room before the image loads.
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG")
    return struct.unpack(">II", head[16:24])


def shots(a: dict) -> str:
    """The app's screenshots, from site/<slug>/shots/.

    They are saved at twice their shown size, unless the app's "shot_scale" says otherwise (1 for
    pictures captured on a screen without Retina).
    """
    if not a.get("shots"):
        return ""
    scale = a.get("shot_scale", 2)
    figures = []
    for name, alt, caption in a["shots"]:
        path = SITE / a["slug"] / "shots" / name
        width, height = png_size(path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:10]
        figures.append(
            f'    <figure class="shot">\n'
            f'      <img src="/{a["slug"]}/shots/{name}?v={digest}" width="{width // scale}" height="{height // scale}" '
            f'alt="{e(alt)}" loading="lazy" decoding="async">\n'
            f"      <figcaption>{e(caption)}</figcaption>\n"
            f"    </figure>"
        )
    return f"""
<section class="block" id="screens" aria-labelledby="screens-title">
  {label("screens", "screens-title")}
  <div class="shots">
{chr(10).join(figures)}
  </div>
</section>
"""


def fact_value(value: str) -> str:
    return f'<a href="https://{e(value)}">{e(value)}</a>' if value.startswith("github.com/") else e(value)


def app_page(a: dict) -> str:
    primary_label, primary_url = a["primary"]
    source = f"https://github.com/{a['repo']}" if a.get("repo") else ""
    links = [("apps", "/#apps")]
    if a.get("site"):
        links.append(("website", a["site"]))
    if source:
        links.append(("source", source))

    facts = list(a["facts"])
    licence = dict(facts).get("Licence")
    meta = [a["kind"], a["where"], a["lang"]] + ([licence] if licence else [])
    meta_line = '<span aria-hidden="true">·</span>'.join(f"<span>{e(m)}</span>" for m in meta)

    icon = DOWNLOAD_ICON if primary_label.startswith("Download") else ""
    actions = [f'<a class="button primary" href="{e(primary_url)}">{icon}{e(primary_label)}</a>']
    if source and primary_url != source:
        actions.append(f'<a class="button" href="{e(source)}">View source</a>')
    # A released app can carry a notice too, such as a disclaimer.
    note = a.get("unreleased") or a.get("notice")
    unreleased = f'\n  <p class="notice">{e(note)}</p>' if note else ""

    install = ""
    if a.get("install"):
        install = f"""
<section class="block" id="install" aria-labelledby="install-title">
  {label("install", "install-title")}
  {installer([a["install"]], a["install"], on_app_page=True)}
</section>
"""

    points = "\n".join(f"    <li><strong>{e(title)}</strong> {e(text)}</li>" for title, text in a["points"])

    downloads = ""
    if a.get("downloads"):
        rows = "\n".join(
            f'      <tr><td>{e(text)}</td><td class="end"><a class="file" href="{e(url)}">{e(file)}</a></td></tr>'
            for text, file, url in a["downloads"]
        )
        download_note = f'\n  <p class="note">{e(a["download_note"])}</p>' if a.get("download_note") else ""
        downloads = f"""
<section class="block" id="downloads" aria-labelledby="downloads-title">
  {label("downloads", "downloads-title")}
  <div class="scroll" tabindex="0" role="region" aria-labelledby="downloads-title">
  <table class="files">
    <tbody>
{rows}
    </tbody>
  </table>
  </div>{download_note}
</section>
"""

    if source:
        facts.append(("Source", source.removeprefix("https://")))
    fact_items = "\n".join(f"    <div><dt>{e(k)}</dt><dd>{fact_value(v)}</dd></div>" for k, v in facts)

    body = f"""<section class="hero app">
  <p class="meta">{meta_line}</p>
  <h1>{e(a['name'])}</h1>
  <p class="lead">{e(a['lead'])}</p>{unreleased}
  <p class="actions">{"".join(actions)}</p>
</section>
{install}{shots(a)}
<section class="block" id="points" aria-labelledby="points-title">
  {label("what it does", "points-title")}
  <ul class="points">
{points}
  </ul>
</section>
{downloads}
<section class="block" id="details" aria-labelledby="details-title">
  {label("facts", "details-title")}
  <dl class="facts">
{fact_items}
  </dl>
</section>"""
    return page(f"{a['name']}: {a['kind']}", a["lead"], f"/{a['slug']}/", body, crumb=a["slug"], links=links, back=True)


def not_found() -> str:
    body = f"""<section class="hero">
  {prompt("# 404")}
  <h1>This page does not exist.</h1>
  <p class="lead">It may have moved. Every app is on the front page.</p>
  <p class="actions"><a class="button primary" href="/">All apps</a></p>
</section>"""
    return page("Not found: sherin.dev", "This page does not exist.", "/404", body)


def main() -> None:
    (SITE / "index.html").write_text(home())
    (SITE / "404.html").write_text(not_found())
    for a in APPS:
        folder = SITE / a["slug"]
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(app_page(a))
    print(f"Wrote index.html and {len(APPS)} app pages")


if __name__ == "__main__":
    main()
