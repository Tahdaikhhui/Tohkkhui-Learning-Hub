# Resource audit — V2

Audit date: 2026-11-28. Original resource Markdown was inspected and preserved. Counts below refer to extracted Markdown link occurrences and unique URLs (trailing slash normalized); repeated URLs are consolidated across tracks.

- tracks: 15
- legacyOccurrences: 913
- unique: 849
- reviewed: 31
- curated: 57
- legacy: 761

## Review criteria

- **Reviewed:** publisher page retrieved or official publisher search result inspected in this session. Access labels apply to the learning material, not every linked feature, certificate, API, compute service or regional enrollment.
- **Curated:** new candidate for subsequent verification. Not assumed free.
- **Legacy:** original listing. Commercial/preview and conditional access flags are conservative title/domain heuristics, not payment verification. Original text is preserved; do not treat its free claims as current.

Some URLs could not be read (Blender pages returned a gateway/payment error, OpenStax URL returned 404, freeCodeCamp and NeetCode had no usable content in the retrieval). These are not treated as reviewed. The old `docs.opencode.ai` URL failed; the current OpenCode docs were inspected at `https://opencode.ai/docs/`.

## Publisher-reviewed entries

| Resource | Access qualification | Publisher URL |
|---|---|---|
| Automate the Boring Stuff with Python | Free learning; optional paid edition | https://automatetheboringstuff.com/ |
| Python for Everybody | Free learning | https://www.py4e.com/ |
| Harvard CS50x | Free learning; optional paid credential | https://cs50.harvard.edu/x/ |
| The Rust Programming Language | Free learning | https://doc.rust-lang.org/book/ |
| The Odin Project | Free learning | https://www.theodinproject.com/ |
| PortSwigger Web Security Academy | Free learning; account may be needed | https://portswigger.net/web-security |
| fast.ai Practical Deep Learning | Free learning; compute may cost | https://course.fast.ai/ |
| Introduction to Statistical Learning | Free learning; optional paid edition | https://www.statlearning.com/ |
| Deep Learning textbook | Free learning; optional paid edition | https://www.deeplearningbook.org/ |
| Google ML Crash Course | Free learning | https://developers.google.com/machine-learning/crash-course |
| pandas getting started | Free learning | https://pandas.pydata.org/docs/getting_started/index.html |
| SQLBolt | Free learning | https://sqlbolt.com/ |
| Google SRE books | Free learning | https://sre.google/books/ |
| MIT 6.5840 Distributed Systems | Free learning; enrollment not included | https://pdos.csail.mit.edu/6.824/ |
| Y Combinator Startup School | Free learning; account required | https://www.startupschool.org/ |
| MIT Missing Semester | Free learning | https://missing.csail.mit.edu/ |
| OSSU Computer Science | Free learning; individual course terms vary | https://github.com/ossu/computer-science |
| A Tour of Go | Free learning | https://go.dev/tour/ |
| Python Tutorial | Free learning | https://docs.python.org/3/tutorial/ |
| Pro Git | Free learning | https://git-scm.com/book/en/v2 |
| MDN Learn Web Development | Free learning | https://developer.mozilla.org/en-US/docs/Learn_web_development |
| OverTheWire Bandit | Free learning | https://overthewire.org/wargames/bandit/ |
| OWASP Juice Shop | Free learning; local setup | https://owasp.org/www-project-juice-shop/ |
| Kubernetes tutorials | Free learning; infrastructure may cost | https://kubernetes.io/docs/tutorials/ |
| Docker get started | Free learning; tool terms vary | https://docs.docker.com/get-started/ |
| Ethereum developer documentation | Free learning; network fees may apply | https://ethereum.org/developers/docs/ |
| Godot documentation | Free learning | https://docs.godotengine.org/en/stable/ |
| OpenLearn | Free learning; course terms vary | https://www.open.edu/openlearn/ |
| Hugging Face LLM Course | Free learning; compute may cost | https://huggingface.co/docs/course/chapter1/1 |
| Hugging Face Agents Course | Free learning; compute may cost | https://huggingface.co/learn/agents-course/unit0/introduction |
| OpenCode documentation | Free learning; model usage may cost | https://opencode.ai/docs/ |

## Remaining work

An exhaustive HTTP and human access review is not yet complete. `tools/audit_links.py` produces a reachability report; HTTP success does not establish free access, and blocked responses do not establish a dead link. Confirm account, region, payment and content access separately. Third-party sites retain their own terms and copyrights. No third-party paid books are copied.
