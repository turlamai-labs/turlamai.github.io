#lang racket/base
(provide config)
;; Postly prefixes site-local paths with /blog. Absolute URLs intentionally
;; link back to the other sections of the parent portal.
(define config
  (hasheq 'title "TurLamAI · 图兰智"
          'base-url "https://jrtx.site/blog"
          'nav '(("图兰智 / Home" . "https://jrtx.site/")
                 ("归档 / Archive" . "/blog/")
                 ("RSS" . "/feed.xml"))))
