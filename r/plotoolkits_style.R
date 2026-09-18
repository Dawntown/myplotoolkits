# Reusable R/ggplot2 style companion for plotoolkits.

register_plotoolkits_fonts <- function(font_paths = character(), quiet = FALSE) {
  paths <- normalizePath(font_paths, mustWork = FALSE)
  paths <- paths[file.exists(paths)]

  if (requireNamespace("sysfonts", quietly = TRUE)) {
    regular <- paths[grepl("regular|normal", basename(paths), ignore.case = TRUE)][1]
    bold <- paths[grepl("bold|semibold", basename(paths), ignore.case = TRUE)][1]
    if (length(regular) == 1L && !is.na(regular)) {
      sysfonts::font_add(
        family = "plotoolkits-sans",
        regular = regular,
        bold = if (length(bold) == 1L && !is.na(bold)) bold else regular
      )
      return("plotoolkits-sans")
    }
  }

  if (!quiet && length(paths) > 0L && !requireNamespace("sysfonts", quietly = TRUE)) {
    warning("sysfonts is unavailable; using the R device sans-serif fallback.", call. = FALSE)
  }
  "sans"
}

use_plotoolkits_style <- function(
    style = c("journal", "conference", "report", "notebook", "presentation", "poster"),
    font_size = NULL,
    preview_dpi = 120,
    save_dpi = NULL,
    font_paths = character(),
    showtext = TRUE
) {
  style <- match.arg(style)
  save_dpi <- save_dpi %||% if (style == "conference") 450 else 300
  defaults <- list(
    journal = list(size = 8, grid = FALSE),
    conference = list(size = 10, grid = FALSE),
    report = list(size = 10, grid = TRUE),
    notebook = list(size = 10, grid = TRUE),
    presentation = list(size = 18, grid = TRUE),
    poster = list(size = 24, grid = TRUE)
  )[[style]]
  font_size <- font_size %||% defaults$size
  family <- register_plotoolkits_fonts(font_paths)

  if (showtext && requireNamespace("showtext", quietly = TRUE)) {
    showtext::showtext_auto(enable = TRUE)
    showtext::showtext_opts(dpi = save_dpi)
  }

  options(bitmapType = "cairo", repr.plot.res = preview_dpi)
  grDevices::pdf.options(useDingbats = FALSE)

  if (requireNamespace("knitr", quietly = TRUE)) {
    knitr::opts_chunk$set(
      dpi = preview_dpi,
      dev = "cairo_pdf",
      dev.args = list(family = family)
    )
  }

  if (requireNamespace("ggplot2", quietly = TRUE)) {
    grid_line <- if (defaults$grid) ggplot2::element_line(color = "#D0D5DF", linewidth = 0.3) else ggplot2::element_blank()
    ggplot2::theme_set(
      ggplot2::theme_minimal(base_family = family, base_size = font_size) +
        ggplot2::theme(
          plot.title = ggplot2::element_text(size = font_size + if (style == "conference") 0 else 1),
          axis.title = ggplot2::element_text(size = font_size),
          axis.text = ggplot2::element_text(size = max(font_size - 1, 1)),
          legend.title = ggplot2::element_text(size = font_size),
          legend.text = ggplot2::element_text(size = max(font_size - 1, 1)),
          panel.grid.minor = ggplot2::element_blank(),
          panel.grid.major = grid_line
        )
    )
  }

  invisible(list(style = style, preview_dpi = preview_dpi, save_dpi = save_dpi, family = family))
}

`%||%` <- function(x, y) if (is.null(x)) y else x
