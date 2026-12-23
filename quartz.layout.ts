import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"

// The sidebar: every folder in reading order. A name in the list matches the start of a file or
// folder name; what is not listed follows, folders first, then by title. The function is sent to
// the browser as text: it must use nothing defined outside itself, and no named inner function
// (the build wraps those in a helper that does not exist in the browser).
const explorer = Component.Explorer({
  sortFn: (a, b) => {
    const order = [
      ...["Hệ-điều-hành", "IELTS", "ZoneB_Dorm"],
      ...["Chương", "Thực-hành", "Ôn-tập", "Đề-thi"],
      ...["Listening", "Reading", "Writing", "Speaking", "Từ-vựng", "On-the-move"],
      ...["Tìm-main-features", "Câu-tả-số-liệu", "Cấu-trúc", "Đề-theo-chủ-đề", "Đổi-cách-nói"],
      ...["Bài-tập", "Ý-tưởng", "Bài-viết"],
      ...["Part-1", "Part-2---Một-câu-chuyện", "Part-2---Đề-theo-chủ-đề"],
    ]
    const [rankA, rankB] = [a, b]
      .map((node) => order.findIndex((name) => node.slugSegment.normalize("NFC").startsWith(name)))
      .map((found) => (found === -1 ? order.length : found))
    if (rankA !== rankB) return rankA - rankB
    if (a.isFolder !== b.isFolder) return a.isFolder ? -1 : 1
    return a.displayName.localeCompare(b.displayName, "vi", { numeric: true, sensitivity: "base" })
  },
})

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [],
  footer: Component.Footer({
    links: {
      GitHub: "https://github.com/chisphung/IT007_UIT",
      "Trang cá nhân": "https://chisphung.github.io/",
    },
  }),
}

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({
      component: Component.Breadcrumbs({ rootName: "Trang chủ" }),
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.ArticleTitle(),
    Component.ContentMeta(),
    Component.TagList(),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    explorer,
  ],
  right: [
    Component.Graph(),
    Component.DesktopOnly(Component.TableOfContents()),
    Component.Backlinks(),
  ],
}

// components for pages that display lists of pages  (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [
    Component.Breadcrumbs({ rootName: "Trang chủ" }),
    Component.ArticleTitle(),
    Component.ContentMeta(),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
      ],
    }),
    explorer,
  ],
  right: [],
}
