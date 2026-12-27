#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Backwards-compatible entrypoint delegating to egova_cli.cli."""

from egova_cli.cli import display_doc, load_articles, load_db, main

__all__ = ["load_db", "load_articles", "display_doc", "main"]

if __name__ == "__main__":
    main()
