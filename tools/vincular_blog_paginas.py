#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import glob
import re
import sys

def main():
    dry_run = "--dry-run" in sys.argv
    files = [f for f in sorted(glob.glob("*.html")) if f not in ("_nw_payload.html", "blog.html")]

    desktop_target = re.compile(
        r'(<li>\s*<a[^>]*href="/anunciar"[^>]*>\s*Anunciar\s*</a>\s*</li>)'
    )
    mobile_target = re.compile(
        r'(<a[^>]*href="/anunciar"[^>]*>\s*Anunciar\s*</a>)'
    )
    footer_target = re.compile(
        r'(<li>\s*<a[^>]*href="/sobre-o-autor"[^>]*>\s*Sobre o Autor\s*</a\s*>\s*</li>)'
    )

    desktop_blog_li = (
        '<li>\n'
        '            <a href="/blog" class="text-sm font-semibold tracking-tight text-blue-950 transition-colors hover:text-brand-orange focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange focus-visible:ring-offset-2">Blog</a>\n'
        '          </li>\n          '
    )
    mobile_blog_a = (
        '<a href="/blog" class="text-sm font-semibold tracking-tight text-blue-950 transition-colors hover:text-brand-orange focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange focus-visible:ring-offset-2">Blog</a>\n            '
    )
    footer_blog_li = (
        '\n            <li>\n'
        '              <a\n'
        '                href="/blog"\n'
        '                class="transition-colors hover:text-brand-orange focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-brand-orange"\n'
        '                >Blog</a\n'
        '              >\n'
        '            </li>'
    )

    for f in files:
        with open(f, "r", encoding="utf-8") as fh:
            c = fh.read()
        if "/blog" in c:
            print(f"{f}: já possui /blog")
            continue

        d_cnt = len(desktop_target.findall(c))
        m_cnt = len(mobile_target.findall(c))
        ft_cnt = len(footer_target.findall(c))
        print(f"{f:34s} | desktop_li={d_cnt}, mobile_a={m_cnt}, footer_li={ft_cnt}")

        if not dry_run:
            c_new = desktop_target.sub(desktop_blog_li + r"\1", c, count=1)
            # Notice mobile_target matches both desktop (inside <li>) and mobile (not inside <li>),
            # so replace the LAST occurrence or match inside #menu-mobile!
            # Better: replace only if not preceded by <li>
            def rep_mobile(m):
                start = m.start()
                ctx = c_new[max(0, start-20):start]
                if "<li>" in ctx:
                    return m.group(0)
                return mobile_blog_a + m.group(0)

            c_new = mobile_target.sub(rep_mobile, c_new)
            c_new = footer_target.sub(r"\1" + footer_blog_li, c_new, count=1)
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(c_new)
            print(f"  -> {f} atualizado com /blog!")

if __name__ == "__main__":
    main()
