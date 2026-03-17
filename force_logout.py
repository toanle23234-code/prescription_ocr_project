
# -*- coding: utf-8 -*-
with open("frontend/index.html", "r", encoding="utf-8") as f:
    text = f.read()

import re
replacement = """<!-- User -->
                      <div class="flex items-center gap-3 pl-3 ml-1 border-l border-slate-200 dark:border-dark-700">
                          <div class="text-right hidden sm:block">
                              <p class="text-sm font-bold leading-none">Hoàng Khang</p>
                              <a href="/login" class="text-xs text-red-500 hover:text-red-600 mt-1 inline-flex items-center gap-1 font-medium"><i data-lucide="log-out" class="w-3 h-3"></i>Ðang xu?t</a>
                          </div>
"""
text = re.sub(r"<!-- User -->(.*?)(<div class=\"w-10 h-10)", replacement + r"\2", text, flags=re.DOTALL)

with open("frontend/index.html", "w", encoding="utf-8") as f:
    f.write(text)

