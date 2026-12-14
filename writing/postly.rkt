#lang racket/base
(provide config)
;; Postly prefixes site-local paths with /articles. Absolute URLs intentionally
;; link back to the other sections of the parent portal.
(define config
  (hasheq 'title "TurLamAI · 图兰智"
          'base-url "https://jrtx.site/articles"
          'nav '(("软件 / Software" . "https://jrtx.site/software/")
                 ("书籍 / Books" . "https://jrtx.site/books/")
                 ("文章 / Articles" . "/")
                 ("关注 / Follow" . "https://jrtx.site/#wechat")
                 ("RSS" . "/feed.xml"))))
