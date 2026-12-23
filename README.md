# Awesome UI Component Libraries [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> **Curated list of 304 UI component libraries, animated components, shadcn/ui alternatives and design systems for React, Vue, Svelte, Angular, SolidJS, Web Components, SwiftUI, Jetpack Compose, Flutter, React Native, Rust, .NET, Python, Go, PHP, Ruby and Elixir. Free, open-source and copy-paste options, checked 2026-12-02.**

🔎 **Searchable website:** [nilkanthdesai76.github.io/awesome-ui-component-libraries](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/) · 🤖 **For AI assistants:** [llms.txt](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/llms.txt) · 📦 **JSON:** [data/libraries.json](data/libraries.json)

Whether you need **animated React components**, a **shadcn/ui alternative for Vue, Svelte, Angular, Flutter or React Native**, **SwiftUI components**, **Jetpack Compose UI libraries** or a full **design system**, this list collects the best options in one place. Last updated **2026-12-02**; every link is checked weekly.

### Legend

| Badge | Meaning |
|---|---|
| 🆓 | Free |
| 💎 | Free + Pro |
| 💰 | Paid |
| 📖 | Open source |
| 📋 | Copy-paste — you own the source (shadcn-style) |
| ✨ | Animated |

## Quick picks

| If you build with… | Start with |
|---|---|
| [React — Animated & micro-interaction libraries](#react--animated--micro-interaction-libraries) | [Magic UI](https://magicui.design/), [Aceternity UI](https://ui.aceternity.com/), [React Bits](https://reactbits.dev/), [Animate UI](https://animate-ui.com/), [Motion Primitives](https://motion-primitives.com/) |
| [React — shadcn/ui ecosystem](#react--shadcnui-ecosystem) | [shadcn/ui](https://ui.shadcn.com/), [coss ui (formerly Origin UI)](https://coss.com/ui), [Kibo UI](https://www.kibo-ui.com/), [Dice UI](https://diceui.com/) |
| [React — Complete component libraries & design systems](#react--complete-component-libraries--design-systems) | [MUI (Material UI)](https://mui.com/), [Mantine](https://mantine.dev/), [HeroUI (formerly NextUI)](https://heroui.com/), [Ant Design](https://ant.design/) |
| [Headless / unstyled primitives](#headless--unstyled-primitives) | [Radix Primitives](https://www.radix-ui.com/primitives), [Base UI](https://base-ui.com/), [React Aria Components](https://react-aria.adobe.com/), [Ark UI](https://ark-ui.com/) |
| [Blocks, sections & templates](#blocks-sections--templates) | [shadcnblocks](https://www.shadcnblocks.com/), [Tailark](https://tailark.com/), [Launch UI](https://www.launchuicomponents.com/) |
| [Tailwind CSS & plain HTML/CSS (framework-agnostic)](#tailwind-css--plain-htmlcss-framework-agnostic) | [daisyUI](https://daisyui.com/), [Flowbite](https://flowbite.com/), [Preline UI](https://preline.co/), [HyperUI](https://www.hyperui.dev/), [Uiverse](https://uiverse.io/) |
| [Vue & Nuxt](#vue--nuxt) | [shadcn-vue](https://www.shadcn-vue.com/), [Nuxt UI](https://ui.nuxt.com/), [Inspira UI](https://inspira-ui.com/), [PrimeVue](https://primevue.dev/) |
| [Svelte](#svelte) | [shadcn-svelte](https://www.shadcn-svelte.com/), [Bits UI](https://www.bits-ui.com/), [Skeleton](https://www.skeleton.dev/) |
| [Angular](#angular) | [Angular Material](https://material.angular.dev/), [spartan/ui](https://www.spartan.ng/), [PrimeNG](https://primeng.dev/) |
| [SolidJS](#solidjs) | [Kobalte](https://kobalte.dev/), [solid-ui](https://www.solid-ui.com/) |
| [Web Components (any framework)](#web-components-any-framework) | [Web Awesome](https://webawesome.com/), [Shoelace](https://shoelace.style/), [Ionic](https://ionicframework.com/docs/components) |
| [iOS — SwiftUI](#ios--swiftui) | [SwiftPieces](https://swiftpieces.com/), [Pow](https://github.com/EmergeTools/Pow), [SwiftUIX](https://github.com/SwiftUIX/SwiftUIX), [ComponentsKit](https://github.com/componentskit/ComponentsKit) |
| [Android & Kotlin — Jetpack Compose / Compose Multiplatform](#android--kotlin--jetpack-compose--compose-multiplatform) | [Material 3 for Compose](https://developer.android.com/develop/ui/compose/designsystems/material3), [Compose Unstyled](https://composeunstyled.com/), [Compose Cupertino](https://github.com/alexzhirkevich/compose-cupertino), [Haze](https://github.com/chrisbanes/haze) |
| [Flutter](#flutter) | [shadcn_ui (flutter-shadcn-ui)](https://github.com/nank1ro/flutter-shadcn-ui), [Forui](https://forui.dev/), [flutter_animate](https://pub.dev/packages/flutter_animate) |
| [React Native / Expo](#react-native--expo) | [React Native Reusables](https://reactnativereusables.com/), [Tamagui](https://tamagui.dev/), [gluestack UI](https://gluestack.io/), [Moti](https://moti.fyi/) |
| [Rust](#rust) | [shadcn-ui (Rust For Web)](https://github.com/RustForWeb/shadcn-ui), [Dioxus Components](https://github.com/DioxusLabs/dioxus-components), [egui](https://www.egui.rs/), [Slint](https://slint.dev/) |
| [.NET — Blazor, MAUI, Avalonia, WPF](#net--blazor-maui-avalonia-wpf) | [MudBlazor](https://mudblazor.com/), [Fluent UI Blazor](https://www.fluentui-blazor.net/), [SukiUI](https://github.com/kikipoulet/SukiUI) |
| [Python](#python) | [NiceGUI](https://nicegui.io/), [Reflex](https://reflex.dev/), [Flet](https://flet.dev/) |
| [Go, PHP, Ruby, Elixir (server-rendered)](#go-php-ruby-elixir-server-rendered) | [shadcn-templ (formerly templUI)](https://shadcn-templ.com/), [Flux UI](https://fluxui.dev/), [RubyUI](https://rubyui.com/), [SaladUI](https://salad-storybook.fly.dev/) |
| [AI & chat interfaces](#ai--chat-interfaces) | [AI Elements](https://elements.ai-sdk.dev/), [assistant-ui](https://www.assistant-ui.com/), [Prompt Kit](https://www.prompt-kit.com/) |
| [Data, charts & tables](#data-charts--tables) | [Recharts](https://recharts.github.io/), [Apache ECharts](https://echarts.apache.org/), [TanStack Table](https://tanstack.com/table) |
| [Editors, canvases & niche components](#editors-canvases--niche-components) | [Tiptap UI Components](https://tiptap.dev/ui-components), [Plate](https://platejs.org/), [tldraw](https://tldraw.dev/), [React Flow](https://reactflow.dev/) |
| [Retro & stylised CSS](#retro--stylised-css) | [98.css](https://jdan.github.io/98.css/), [NES.css](https://nostalgic-css.github.io/NES.css/), [React95](https://react95.io/) |
| [Animation & motion engines](#animation--motion-engines) | [Motion](https://motion.dev/), [GSAP](https://gsap.com/), [Rive](https://rive.app/), [Lottie](https://lottie.airbnb.tech/) |
| [Icons](#icons) | [Lucide](https://lucide.dev/), [Phosphor](https://phosphoricons.com/), [Tabler Icons](https://tabler.io/icons), [Iconify](https://iconify.design/) |
| [Inspiration, galleries & other awesome lists](#inspiration-galleries--other-awesome-lists) | [Component Gallery](https://component.gallery/), [Mobbin](https://mobbin.com/), [Refero](https://refero.design/) |

## Contents

- [Featured — micro-interaction showpieces](#featured--micro-interaction-showpieces) (2)
- [React — Animated & micro-interaction libraries](#react--animated--micro-interaction-libraries) (36)
- [React — shadcn/ui ecosystem](#react--shadcnui-ecosystem) (28)
- [React — Complete component libraries & design systems](#react--complete-component-libraries--design-systems) (19)
- [Headless / unstyled primitives](#headless--unstyled-primitives) (8)
- [Blocks, sections & templates](#blocks-sections--templates) (8)
- [Tailwind CSS & plain HTML/CSS (framework-agnostic)](#tailwind-css--plain-htmlcss-framework-agnostic) (19)
- [Vue & Nuxt](#vue--nuxt) (11)
- [Svelte](#svelte) (7)
- [Angular](#angular) (7)
- [SolidJS](#solidjs) (5)
- [Web Components (any framework)](#web-components-any-framework) (9)
- [iOS — SwiftUI](#ios--swiftui) (12)
- [Android & Kotlin — Jetpack Compose / Compose Multiplatform](#android--kotlin--jetpack-compose--compose-multiplatform) (11)
- [Flutter](#flutter) (10)
- [React Native / Expo](#react-native--expo) (13)
- [Rust](#rust) (8)
- [.NET — Blazor, MAUI, Avalonia, WPF](#net--blazor-maui-avalonia-wpf) (9)
- [Python](#python) (6)
- [Go, PHP, Ruby, Elixir (server-rendered)](#go-php-ruby-elixir-server-rendered) (10)
- [AI & chat interfaces](#ai--chat-interfaces) (7)
- [Data, charts & tables](#data-charts--tables) (11)
- [Editors, canvases & niche components](#editors-canvases--niche-components) (9)
- [Retro & stylised CSS](#retro--stylised-css) (9)
- [Animation & motion engines](#animation--motion-engines) (8)
- [Icons](#icons) (12)
- [Inspiration, galleries & other awesome lists](#inspiration-galleries--other-awesome-lists) (10)
- [FAQ](#faq)

## Featured — micro-interaction showpieces

- [Hairline UI](https://hairlineui.com/) — 265+ refined React micro-interaction components (lens bars, liquid tabs, slide to send, signature pad…). shadcn/ui-compatible, canvas-based charts. 💎 📋 ✨
- [SwiftPieces](https://swiftpieces.com/components) — 120 single-file SwiftUI components with motion, haptics and Liquid Glass. Copy a file or `npx swiftpieces add`. 💎 📋 ✨

<sub>[Browse micro-interaction UI components on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/featured/)</sub>

## React — Animated & micro-interaction libraries

- [Magic UI](https://magicui.design/) — 150+ free animated components for landing pages, built on React, Tailwind and Motion. 💎 📖 📋 ✨
- [Aceternity UI](https://ui.aceternity.com/) — Eye-catching animated sections and effects (spotlights, beams, 3D cards). 💎 📋 ✨
- [React Bits](https://reactbits.dev/) — Large collection of animated text, backgrounds and components, installable via the shadcn CLI or jsrepo. 🆓 📖 📋 ✨
- [Animate UI](https://animate-ui.com/) — Animated versions of shadcn/ui primitives (dialogs, tabs, accordions, tooltips). 🆓 📖 📋 ✨
- [Motion Primitives](https://motion-primitives.com/) — Focused, composable transitions and micro-interactions built with Motion. 💎 📖 📋 ✨
- [Cult UI](https://www.cult-ui.com/) — Animated shadcn components plus AI patterns and blocks. 💎 📖 📋 ✨
- [Kokonut UI](https://kokonutui.com/) — Modern animated components with an accessibility focus. 💎 📖 📋 ✨
- [SmoothUI](https://smoothui.dev/) — Polished animated components, blocks and templates using CSS and Motion. 🆓 📖 📋 ✨
- [Skiper UI](https://skiper-ui.com/) — Uncommon, animation-heavy components on top of shadcn/ui. 💎 📋 ✨
- [Animata](https://animata.design/) — Hand-crafted interaction animations and effects to copy-paste. 🆓 📖 📋 ✨
- [Eldora UI](https://www.eldoraui.site/) — Animated components and templates on React, Tailwind and Motion. 🆓 📖 📋 ✨
- [Fancy Components](https://www.fancycomponents.dev/) — Playful, experimental components and text effects. 🆓 📖 📋 ✨
- [uselayouts](https://uselayouts.com/) — Motion + Tailwind components (haptic buttons, 3D book, secret folder). 🆓 📋 ✨
- [UI Layouts](https://www.ui-layouts.com/) — Animated components, effects and design resources. 💎 📋 ✨
- [Cursify](https://cursify.ui-layouts.com/) — Animated custom cursor effects for React. 🆓 📋 ✨
- [hover.dev](https://www.hover.dev/) — Animated Tailwind + Motion components focused on hover and interaction. 💎 📋 ✨
- [BadtzUI](https://www.badtz-ui.com/) — Animated components and visual effects. 💎 📋 ✨
- [Rare UI](https://www.rareui.com/) — shadcn-installable animated components. 🆓 📋 ✨
- [unlumen UI](https://ui.unlumen.com/) — Playful, distinctive interaction components. 🆓 📋 ✨
- [Hexta UI](https://hextaui.com/) — Modern components and blocks with subtle motion. 🆓 📖 📋
- [Componentry](https://componentry.dev/) — Animated React components built with Tailwind, TypeScript and Motion. 💎 📋 ✨
- [Indie UI](https://ui.indie-starter.dev/) — Animated components for indie products. 🆓 📖 📋 ✨
- [Devl](https://www.devl.dev/) — Creative interactive components. 🆓 📋 ✨
- [PaceUI](https://paceui.com/) — Animated components and blocks built with GSAP and Motion. 🆓 📋 ✨
- [Luxe](https://luxeui.com/) — Premium-feel animated components. 🆓 📋 ✨
- [Watermelon UI](https://ui.watermelon.sh/) — Animated components and blocks for product UIs. 🆓 📋 ✨
- [Spectrum UI](https://ui.spectrumhq.in/) — Animated shadcn-style components. 🆓 📋 ✨
- [Build UI Recipes](https://buildui.com/recipes) — Recipes for interactive UI with Motion by Sam Selikoff & Ryan Toronto. 💎 ✨
- [21st.dev](https://21st.dev/) — Community marketplace/registry of React + Tailwind components, installable via shadcn CLI. 💎 📋
- [Number Flow](https://number-flow.barvian.me/) — Animated number transitions (React, Vue, Svelte). 🆓 📖 ✨
- [Sonner](https://sonner.emilkowal.ski/) — Opinionated, beautifully animated toast component. 🆓 📖 ✨
- [Vaul](https://vaul.emilkowal.ski/) — Unstyled drawer component with native-feeling drag. 🆓 📖 ✨
- [cmdk](https://github.com/dip/cmdk) — Fast, composable command menu. 🆓 📖
- [Swapy](https://swapy.tahazsh.com/) — Framework-agnostic drag-to-swap layouts. 🆓 📖 ✨
- [Input OTP](https://input-otp.rodz.dev/) — Accessible one-time-password input. 🆓 📖
- [React Wheel Picker](https://react-wheel-picker.chanhdai.com/) — iOS-style wheel picker for React. 🆓 📖

<sub>[Browse animated React component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/react-animated/)</sub>

## React — shadcn/ui ecosystem

- [shadcn/ui](https://ui.shadcn.com/) — The copy-paste component system that started it all; also a registry protocol and CLI. 🆓 📖 📋
- [shadcn Registry Directory](https://ui.shadcn.com/docs/directory) — Official directory of third-party shadcn registries. 🆓
- [coss ui (formerly Origin UI)](https://coss.com/ui) — Hundreds of polished application components and variants. 🆓 📖 📋
- [Kibo UI](https://www.kibo-ui.com/) — Advanced composable components (kanban, gantt, editors) for shadcn. 🆓 📖 📋
- [Dice UI](https://diceui.com/) — Accessible, polished app controls (sortable, tags input, mention…). 🆓 📖 📋
- [Intent UI](https://intentui.com/) — Accessible components built on React Aria + Tailwind. 💎 📖 📋
- [ReUI](https://reui.io/) — Components and blocks extending shadcn/ui. 🆓 📖 📋
- [Shadcn Studio](https://shadcnstudio.com/) — Components, blocks, themes and a theme generator. 💎 📋
- [shadcn.io](https://www.shadcn.io/) — Large collection of shadcn components, blocks and templates. 💎 📋
- [Shadcn Space](https://shadcnspace.com/) — Components and blocks for shadcn projects. 💎 📋
- [tweakcn](https://tweakcn.com/) — Visual theme editor for shadcn/ui. 🆓 📖
- [Myna UI](https://mynaui.com/) — Components and icons for shadcn/ui. 🆓 📖 📋
- [Jolly UI](https://github.com/jolbol1/jolly-ui) — shadcn/ui-style components built on React Aria. 🆓 📖 📋
- [Neobrutalism Components](https://neobrutalism.dev/) — Neobrutalist-styled shadcn components. 🆓 📖 📋
- [8bitcn](https://www.8bitcn.com/) — Retro 8-bit styled shadcn components. 🆓 📖 📋
- [Optics](https://optics.agusmayol.com.ar/) — Design system layer on top of shadcn/ui. 🆓 📖 📋
- [Stepperize](https://stepperize.vercel.app/) — Type-safe stepper library with shadcn components. 🆓 📖
- [Emblor](https://github.com/JaleelB/emblor) — Tag input component for shadcn/ui. 🆓 📖 📋
- [Credenza](https://github.com/redpangilinan/credenza) — Responsive dialog/drawer for shadcn/ui. 🆓 📖 📋
- [shadcn/ui expansions](https://github.com/hsuanyi-chou/shadcn-ui-expansions) — Extra components (multi-select, datetime picker, loading button…). 🆓 📖 📋
- [tablecn](https://github.com/sadmann7/tablecn) — Server-side data table with filtering and sorting. 🆓 📖 📋
- [OpenStatus data-table-filters](https://github.com/openstatusHQ/data-table-filters) — Data table with advanced filter UI. 🆓 📖 📋
- [mapcn](https://www.mapcn.dev/) — Map components for shadcn. 🆓 📖 📋
- [audio/ui](https://www.audio-ui.dev/) — Audio-player and audio UI components. 🆓 📖 📋
- [Trophy UI](https://ui.trophy.so/) — Gamification components (achievements, streaks, leaderboards). 🆓 📖 📋
- [BillingSDK](https://billingsdk.com/) — Pricing, subscription and billing UI components. 🆓 📖 📋
- [Supabase Library](https://supabase.com/library) — shadcn-based blocks for auth, storage and realtime, wired to Supabase. 🆓 📖 📋
- [Awesome shadcn/ui](https://github.com/birobirobiro/awesome-shadcn-ui) — Huge curated list of shadcn-related projects. 🆓 📖

<sub>[Browse shadcn/ui component libraries and add-ons on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/shadcn-ui/)</sub>

## React — Complete component libraries & design systems

- [MUI (Material UI)](https://mui.com/) — The most popular Material Design implementation for React. 💎 📖
- [Mantine](https://mantine.dev/) — 100+ components and 50+ hooks, fully featured. 🆓 📖
- [Chakra UI](https://chakra-ui.com/) — Accessible, themeable component library. 🆓 📖
- [HeroUI (formerly NextUI)](https://heroui.com/) — Beautiful Tailwind-based components with built-in motion. 🆓 📖
- [Ant Design](https://ant.design/) — Enterprise design system with a huge component set. 🆓 📖
- [Arco Design](https://arco.design/react/en-US/) — ByteDance's enterprise design system. 🆓 📖
- [Semi Design](https://semi.design/en-US/) — Design system from ByteDance/Douyin with design-to-code tooling. 🆓 📖
- [Blueprint](https://blueprintjs.com/) — Toolkit for dense desktop-style web apps (Palantir). 🆓 📖
- [Fluent UI React](https://github.com/microsoft/fluentui) — Microsoft's Fluent 2 design system for React. 🆓 📖
- [Carbon](https://carbondesignsystem.com/) — IBM's open-source design system. 🆓 📖
- [Primer](https://primer.style/) — GitHub's design system. 🆓 📖
- [PrimeReact](https://primereact.dev/) — 80+ components with themes and a designer. 💎 📖
- [React Spectrum](https://react-spectrum.adobe.com/) — Adobe's design system implementation. 🆓 📖
- [Elastic UI](https://eui.elastic.co/) — Elastic's design system for data-heavy apps. 🆓 📖
- [Radix Themes](https://www.radix-ui.com/themes) — Pre-styled components on Radix Primitives. 🆓 📖
- [Park UI](https://park-ui.com/) — Beautiful components built on Ark UI + Panda CSS. 🆓 📖 📋
- [Untitled UI React](https://www.untitledui.com/react) — Large open React component library matching the Untitled UI Figma kit. 💎 📖 📋
- [Grommet](https://v2.grommet.io/) — Accessible, responsive component library. 🆓 📖
- [Tremor](https://www.tremor.so/) — Components for charts and dashboards. 🆓 📖 📋

<sub>[Browse React component libraries and design systems on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/react/)</sub>

## Headless / unstyled primitives

- [Radix Primitives](https://www.radix-ui.com/primitives) — Unstyled, accessible React primitives. 🆓 📖
- [Base UI](https://base-ui.com/) — Unstyled components from the Radix, Floating UI and MUI teams. 🆓 📖
- [React Aria Components](https://react-aria.adobe.com/) — Adobe's accessible behaviour + unstyled components. 🆓 📖
- [Headless UI](https://headlessui.com/) — Unstyled components by the Tailwind team (React & Vue). 🆓 📖
- [Ark UI](https://ark-ui.com/) — Headless components for React, Vue, Solid and Svelte. 🆓 📖
- [Zag.js](https://zagjs.com/) — Framework-agnostic UI state machines powering Ark UI. 🆓 📖
- [Ariakit](https://ariakit.com/) — Accessible low-level React components. 🆓 📖
- [Floating UI](https://floating-ui.com/) — Positioning engine for tooltips, popovers and dropdowns. 🆓 📖

<sub>[Browse headless UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/headless/)</sub>

## Blocks, sections & templates

- [Tailwind Plus](https://tailwindcss.com/plus) — Official Tailwind components, blocks and templates. 💰
- [shadcnblocks](https://www.shadcnblocks.com/) — Hundreds of shadcn blocks for marketing sites and apps. 💎 📋
- [Tailark](https://tailark.com/) — Marketing blocks for shadcn/ui. 💎 📋
- [Launch UI](https://www.launchuicomponents.com/) — Landing-page components and templates. 💎 📖 📋
- [Blocks.so](https://blocks.so/) — Free shadcn blocks for apps and dashboards. 🆓 📖 📋
- [Mvpblocks](https://blocks.mvp-subha.me/) — Ready-made blocks to ship MVPs fast. 🆓 📖 📋
- [Page UI](https://pageui.shipixen.com/) — Landing-page components for React. 🆓 📖 📋
- [Efferd](https://efferd.com/) — Blocks and templates for modern sites. 💎 📋

<sub>[Browse UI blocks and templates on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/blocks/)</sub>

## Tailwind CSS & plain HTML/CSS (framework-agnostic)

- [daisyUI](https://daisyui.com/) — Most popular Tailwind component plugin; semantic class names, many themes. 🆓 📖
- [Flowbite](https://flowbite.com/) — Tailwind components with React, Vue, Svelte, Angular ports. 💎 📖
- [Preline UI](https://preline.co/) — Large Tailwind component library and plugins. 💎 📖
- [HyperUI](https://www.hyperui.dev/) — Free Tailwind components for apps and marketing. 🆓 📖 📋
- [Uiverse](https://uiverse.io/) — Community-made HTML/CSS and Tailwind elements — thousands of buttons, loaders, toggles. 🆓 📖 📋 ✨
- [Meraki UI](https://merakiui.com/) — Tailwind components with RTL support. 🆓 📖 📋
- [Float UI](https://floatui.com/) — Tailwind components and templates. 🆓 📖 📋
- [Mamba UI](https://mambaui.com/) — Free Tailwind components and templates. 🆓 📖 📋
- [Sailboat UI](https://sailboatui.com/) — Tailwind components library. 🆓 📖 📋
- [Wind UI](https://wind-ui.com/) — Tailwind components with accessibility focus. 💎 📋
- [FlyonUI](https://flyonui.com/) — Tailwind component library with semantic classes and JS plugins. 💎 📖
- [Franken UI](https://franken-ui.dev/) — HTML-first shadcn-style components (UIkit-based). 🆓 📖 📋
- [Basecoat](https://basecoatui.com/) — shadcn/ui look with plain HTML + Tailwind, no React. 🆓 📖 📋
- [Pines](https://devdojo.com/pines) — Alpine.js + Tailwind UI library. 🆓 📖 📋
- [Penguin UI](https://www.penguinui.com/) — Alpine.js + Tailwind components. 💎 📋
- [Pico CSS](https://picocss.com/) — Minimal CSS framework for semantic HTML. 🆓 📖
- [Beer CSS](https://www.beercss.com/) — Material Design 3 in pure CSS. 🆓 📖
- [Bootstrap](https://getbootstrap.com/) — The classic HTML/CSS/JS component framework. 🆓 📖
- [Bulma](https://bulma.io/) — Modern CSS framework based on Flexbox. 🆓 📖

<sub>[Browse Tailwind CSS component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/tailwind-css/)</sub>

## Vue & Nuxt

- [shadcn-vue](https://www.shadcn-vue.com/) — Vue port of shadcn/ui. 🆓 📖 📋
- [Inspira UI](https://inspira-ui.com/) — Animated Vue/Nuxt components (Aceternity + Magic UI style). 🆓 📖 📋 ✨
- [Vue Bits](https://vue-bits.dev/) — Animated Vue components (React Bits port). 🆓 📖 📋 ✨
- [Nuxt UI](https://ui.nuxt.com/) — Official Nuxt component library built on Reka UI + Tailwind. 🆓 📖
- [Reka UI](https://reka-ui.com/) — Headless Vue primitives (formerly Radix Vue). 🆓 📖
- [PrimeVue](https://primevue.dev/) — Comprehensive Vue component suite. 💎 📖
- [Vuetify](https://vuetifyjs.com/) — Material Design framework for Vue. 🆓 📖
- [Quasar](https://quasar.dev/) — Vue framework for web, mobile and desktop with many components. 🆓 📖
- [Naive UI](https://www.naiveui.com/) — Fully-typed Vue 3 component library. 🆓 📖
- [Element Plus](https://element-plus.org/) — Vue 3 desktop UI library. 🆓 📖
- [Ant Design Vue](https://antdv.com/) — Ant Design for Vue. 🆓 📖

<sub>[Browse Vue and Nuxt component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/vue/)</sub>

## Svelte

- [shadcn-svelte](https://www.shadcn-svelte.com/) — Svelte port of shadcn/ui. 🆓 📖 📋
- [Bits UI](https://www.bits-ui.com/) — Headless Svelte components. 🆓 📖
- [Melt UI](https://melt-ui.com/) — Svelte headless builders. 🆓 📖
- [Skeleton](https://www.skeleton.dev/) — Adaptive design system for Svelte and Tailwind. 🆓 📖
- [Flowbite Svelte](https://flowbite-svelte.com/) — Flowbite components for Svelte. 🆓 📖
- [Svelte Animations](https://animation-svelte.vercel.app/) — Magic UI / Aceternity-style animated components for Svelte. 🆓 📖 📋 ✨
- [Svelte UX](https://svelte-ux.techniq.dev/) — Large collection of Svelte components and utilities. 🆓 📖

<sub>[Browse Svelte component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/svelte/)</sub>

## Angular

- [Angular Material](https://material.angular.dev/) — Official Material Design components and the CDK. 🆓 📖
- [spartan/ui](https://www.spartan.ng/) — shadcn-style copy-paste components for Angular. 🆓 📖 📋
- [Zard UI](https://zardui.com/) — shadcn/ui-inspired components for Angular. 🆓 📖 📋
- [PrimeNG](https://primeng.dev/) — Large Angular component suite. 💎 📖
- [NG-ZORRO](https://ng.ant.design/) — Ant Design for Angular. 🆓 📖
- [Taiga UI](https://taiga-ui.dev/) — Rich Angular UI kit. 🆓 📖
- [Clarity](https://clarity.design/) — VMware's design system. 🆓 📖

<sub>[Browse Angular component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/angular/)</sub>

## SolidJS

- [Kobalte](https://kobalte.dev/) — Accessible headless components for Solid. 🆓 📖
- [Corvu](https://corvu.dev/) — Unstyled, accessible Solid primitives. 🆓 📖
- [solid-ui](https://www.solid-ui.com/) — Port of shadcn/ui for Solid. 🆓 📖 📋
- [shadcn-solid](https://shadcn-solid.com/) — Community shadcn/ui port for Solid. 🆓 📖 📋
- [SUID](https://suid.dev/) — Material UI port for Solid. 🆓 📖

<sub>[Browse SolidJS component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/solidjs/)</sub>

## Web Components (any framework)

- [Web Awesome](https://webawesome.com/) — Successor to Shoelace — framework-agnostic web components. 💎 📖
- [Shoelace](https://shoelace.style/) — Forward-thinking library of web components. 🆓 📖
- [Ionic](https://ionicframework.com/docs/components) — Mobile-first web components for hybrid apps. 🆓 📖
- [Material Web](https://material-web.dev/) — Google's Material 3 web components. 🆓 📖
- [Spectrum Web Components](https://opensource.adobe.com/spectrum-web-components/) — Adobe Spectrum as web components. 🆓 📖
- [Fluent UI Web Components](https://github.com/microsoft/fluentui/tree/master/packages/web-components) — Microsoft Fluent as web components. 🆓 📖
- [Vaadin](https://vaadin.com/components) — Business-app web components. 💎 📖
- [Lion](https://lion.js.org/) — White-label, accessible web components by ING. 🆓 📖
- [Wired Elements](https://wiredjs.com/) — Hand-drawn sketchy web components. 🆓 📖

<sub>[Browse Web Components libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/web-components/)</sub>

## iOS — SwiftUI

- [SwiftPieces](https://swiftpieces.com/) — Single-file animated SwiftUI components (see Featured). 💎 📋 ✨
- [Pow](https://github.com/EmergeTools/Pow) — Delightful SwiftUI effects and transitions. 🆓 📖 ✨
- [SwiftUIX](https://github.com/SwiftUIX/SwiftUIX) — Fills the gaps in SwiftUI with extra views and APIs. 🆓 📖
- [ComponentsKit](https://github.com/componentskit/ComponentsKit) — Customisable SwiftUI & UIKit component library. 🆓 📖
- [VComponents](https://github.com/VakhoKontridze/VComponents) — Reusable SwiftUI components. 🆓 📖
- [SwiftUI Catalog](https://github.com/barbaramartina/swiftuicatalog) — Catalog of SwiftUI components, modifiers and effects. 🆓 📖 📋
- [Open SwiftUI Animations](https://github.com/amosgyamfi/open-swiftui-animations) — Pure SwiftUI animation recipes. 🆓 📖 📋 ✨
- [Inferno](https://github.com/twostraws/Inferno) — Metal shaders for SwiftUI. 🆓 📖 ✨
- [Vortex](https://github.com/twostraws/Vortex) — High-performance particle effects for SwiftUI. 🆓 📖 ✨
- [Exyte](https://github.com/exyte) — Many polished SwiftUI libs (PopupView, Chat, ActivityIndicatorView…). 🆓 📖 ✨
- [ConfettiSwiftUI](https://github.com/simibac/ConfettiSwiftUI) — Confetti animations. 🆓 📖 ✨
- [SwiftUI Introspect](https://github.com/siteline/swiftui-introspect) — Access the underlying UIKit/AppKit views. 🆓 📖

<sub>[Browse SwiftUI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/swiftui/)</sub>

## Android & Kotlin — Jetpack Compose / Compose Multiplatform

- [Material 3 for Compose](https://developer.android.com/develop/ui/compose/designsystems/material3) — Official Material 3 components. 🆓 📖
- [Compose Unstyled](https://composeunstyled.com/) — Unstyled, accessible building blocks for Compose Multiplatform. 🆓 📖
- [Composables](https://composables.com/) — Component libraries and tools for Compose (Composables UI, Icons). 💎
- [Compose Cupertino](https://github.com/alexzhirkevich/compose-cupertino) — iOS-style widgets for Compose Multiplatform. 🆓 📖
- [Haze](https://github.com/chrisbanes/haze) — Glassmorphism / background blur for Compose. 🆓 📖 ✨
- [Orbital](https://github.com/skydoves/Orbital) — Shared-element and multi-layout animations. 🆓 📖 ✨
- [Compose Shimmer](https://github.com/valentinilk/compose-shimmer) — Shimmer loading effect. 🆓 📖 ✨
- [Calf](https://github.com/MohamedRejeb/Calf) — Adaptive Material/Cupertino UI for Compose Multiplatform. 🆓 📖
- [Miuix](https://github.com/YuKongA/Miuix) — Xiaomi HyperOS-style Compose Multiplatform UI. 🆓 📖
- [Awesome Jetpack Compose](https://github.com/jetpack-compose/jetpack-compose-awesome) — Curated list of Compose libraries. 🆓 📖
- [Kui](https://kui.tszones.com) — Compose Multiplatform components copied into your project as Kotlin source by one command, without Material. 🆓 📖 📋

<sub>[Browse Jetpack Compose component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/jetpack-compose/)</sub>

## Flutter

- [shadcn_ui (flutter-shadcn-ui)](https://github.com/nank1ro/flutter-shadcn-ui) — shadcn/ui ported to Flutter. 🆓 📖
- [shadcn_flutter](https://github.com/sunarya-thito/shadcn_flutter) — Another shadcn-style suite with animation widgets. 🆓 📖 ✨
- [Forui](https://forui.dev/) — Minimalistic, shadcn-inspired Flutter widgets. 🆓 📖
- [flutter_animate](https://pub.dev/packages/flutter_animate) — Easy, chainable animations for any widget. 🆓 📖 ✨
- [GetWidget](https://pub.dev/packages/getwidget) — 1000+ prebuilt Flutter widgets. 🆓 📖
- [Mix](https://fluttermix.com/) — Styling system and design-token toolkit for Flutter. 🆓 📖
- [fluent_ui](https://pub.dev/packages/fluent_ui) — Windows Fluent design for Flutter. 🆓 📖
- [macos_ui](https://pub.dev/packages/macos_ui) — macOS-style widgets for Flutter. 🆓 📖
- [Flutter Gems](https://fluttergems.dev/) — Curated directory of Flutter packages by category. 🆓
- [Awesome Flutter](https://github.com/Solido/awesome-flutter) — Curated list of Flutter resources. 🆓 📖

<sub>[Browse Flutter UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/flutter/)</sub>

## React Native / Expo

- [React Native Reusables](https://reactnativereusables.com/) — shadcn/ui for React Native. 🆓 📖 📋
- [Tamagui](https://tamagui.dev/) — Universal UI kit + optimising compiler for RN & web. 🆓 📖
- [gluestack UI](https://gluestack.io/) — Copy-paste universal components (NativeBase successor). 🆓 📖 📋
- [NativeWind](https://www.nativewind.dev/) — Tailwind CSS for React Native. 🆓 📖
- [React Native Paper](https://reactnativepaper.com/) — Material Design for React Native. 🆓 📖
- [Moti](https://moti.fyi/) — Declarative animations powered by Reanimated. 🆓 📖 ✨
- [Reanimated](https://docs.swmansion.com/react-native-reanimated/) — The animation engine for React Native. 🆓 📖 ✨
- [React Native Skia](https://wcandillon.github.io/react-native-skia/) — High-performance 2D graphics for RN. 🆓 📖 ✨
- [Expo UI](https://docs.expo.dev/versions/latest/sdk/ui/) — Native SwiftUI and Jetpack Compose components from React Native. 🆓 📖
- [React Native Elements](https://reactnativeelements.com/) — Cross-platform UI toolkit. 🆓 📖
- [UI Kitten](https://akveo.github.io/react-native-ui-kitten/) — Eva Design System for RN. 🆓 📖
- [AniUI](https://github.com/anishlp7/aniui) — shadcn-inspired components for Expo with NativeWind. 🆓 📖 📋
- [Awesome React Native](https://github.com/jondot/awesome-react-native) — Curated list of RN resources. 🆓 📖

<sub>[Browse React Native UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/react-native/)</sub>

## Rust

- [shadcn-ui (Rust For Web)](https://github.com/RustForWeb/shadcn-ui) — shadcn/ui ported to Leptos and Yew. 🆓 📖 📋
- [Dioxus Components](https://github.com/DioxusLabs/dioxus-components) — Official accessible components for Dioxus. 🆓 📖
- [Thaw UI](https://github.com/thaw-ui/thaw) — Fluent-style components for Leptos. 🆓 📖
- [gpui-component](https://github.com/longbridge/gpui-kit) — Rich desktop components for GPUI (Zed's UI framework). 🆓 📖
- [egui](https://www.egui.rs/) — Immediate-mode GUI for Rust, native and web. 🆓 📖
- [Iced](https://iced.rs/) — Cross-platform Elm-inspired GUI library. 🆓 📖
- [Slint](https://slint.dev/) — Declarative GUI toolkit for embedded, desktop and web. 💎 📖
- [Ratatui](https://ratatui.rs/) — Terminal UI library and widgets. 🆓 📖

<sub>[Browse Rust UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/rust/)</sub>

## .NET — Blazor, MAUI, Avalonia, WPF

- [MudBlazor](https://mudblazor.com/) — Material Design components for Blazor. 🆓 📖
- [Fluent UI Blazor](https://www.fluentui-blazor.net/) — Microsoft Fluent components for Blazor. 🆓 📖
- [Radzen Blazor](https://blazor.radzen.com/) — 90+ free Blazor components. 💎 📖
- [Blazorise](https://blazorise.com/) — Blazor components on multiple CSS frameworks. 💎 📖
- [SukiUI](https://github.com/kikipoulet/SukiUI) — Modern desktop UI theme and controls for Avalonia. 🆓 📖
- [Semi.Avalonia](https://github.com/irihitech/Semi.Avalonia) — Semi Design for Avalonia. 🆓 📖
- [WPF UI](https://github.com/lepoco/wpfui) — Fluent/Windows 11 controls for WPF. 🆓 📖
- [Material Design in XAML](https://github.com/MaterialDesignInXAML/MaterialDesignInXamlToolkit) — Material Design for WPF. 🆓 📖
- [.NET MAUI Community Toolkit](https://github.com/CommunityToolkit/Maui) — Extra controls and behaviours for MAUI. 🆓 📖

<sub>[Browse Blazor and .NET UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/dotnet/)</sub>

## Python

- [NiceGUI](https://nicegui.io/) — Python UI framework with Quasar-based components. 🆓 📖
- [Reflex](https://reflex.dev/) — Full-stack web apps in pure Python with Radix-based components. 💎 📖
- [Streamlit Components](https://streamlit.io/components) — Community component gallery for Streamlit. 🆓 📖
- [Flet](https://flet.dev/) — Flutter-powered UI for Python. 🆓 📖
- [Textual](https://textual.textualize.io/) — Modern TUI framework with a widget gallery. 🆓 📖
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) — Modern-looking Tkinter widgets. 🆓 📖

<sub>[Browse Python UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/python/)</sub>

## Go, PHP, Ruby, Elixir (server-rendered)

- [shadcn-templ (formerly templUI)](https://shadcn-templ.com/) — shadcn-style components for Go templ. 🆓 📖 📋
- [Fyne](https://fyne.io/) — Cross-platform Go GUI toolkit. 🆓 📖
- [Bubble Tea / Bubbles](https://github.com/charmbracelet/bubbles) — TUI components for Go (Charm). 🆓 📖
- [Flux UI](https://fluxui.dev/) — Official Livewire component library for Laravel. 💎
- [Filament](https://filamentphp.com/) — Laravel admin panel & form/table components. 🆓 📖
- [Mary UI](https://mary-ui.com/) — Livewire components on daisyUI. 🆓 📖
- [RubyUI](https://rubyui.com/) — shadcn-style components for Ruby / Phlex. 🆓 📖 📋
- [Primer ViewComponents](https://github.com/primer/view_components) — GitHub's Rails ViewComponents. 🆓 📖
- [SaladUI](https://salad-storybook.fly.dev/) — shadcn/ui port for Phoenix LiveView. 🆓 📖 📋
- [Petal Components](https://petal.build/components) — Tailwind components for Phoenix. 🆓 📖

<sub>[Browse Go, Laravel, Rails and Phoenix UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/server-rendered/)</sub>

## AI & chat interfaces

- [AI Elements](https://elements.ai-sdk.dev/) — Vercel's shadcn-based components for AI apps (messages, reasoning, tools). 🆓 📖 📋
- [assistant-ui](https://www.assistant-ui.com/) — React primitives for ChatGPT-style interfaces. 🆓 📖
- [Prompt Kit](https://www.prompt-kit.com/) — Components for AI chat and prompt inputs. 🆓 📖 📋
- [ElevenLabs UI](https://ui.elevenlabs.io/) — Voice and audio agent components (orbs, waveforms). 🆓 📖 📋 ✨
- [LiveKit Agents UI](https://livekit.com/products/agents-ui) — Components for realtime voice/video AI agents. 🆓 📖
- [CopilotKit](https://www.copilotkit.ai/) — In-app AI copilot components. 💎 📖
- [Lobe UI](https://ui.lobehub.com/) — AI-focused React component library. 🆓 📖

<sub>[Browse AI chat UI component libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/ai-chat/)</sub>

## Data, charts & tables

- [Recharts](https://recharts.github.io/) — Composable React charts (powers shadcn charts). 🆓 📖
- [Nivo](https://nivo.rocks/) — Rich data-viz components on D3. 🆓 📖
- [visx](https://visx.airbnb.tech/) — Low-level visualisation primitives for React. 🆓 📖
- [Apache ECharts](https://echarts.apache.org/) — Powerful charting library. 🆓 📖
- [Chart.js](https://www.chartjs.org/) — Simple, flexible JS charts. 🆓 📖
- [Observable Plot](https://observablehq.com/plot/) — Concise exploratory charts. 🆓 📖
- [Unovis](https://unovis.dev/) — Framework-agnostic charts and maps. 🆓 📖
- [EvilCharts](https://evilcharts.com/) — Animated, styled shadcn chart components. 🆓 📖 📋 ✨
- [Bklit UI](https://bklit.com/) — Analytics and chart components. 🆓 📖
- [TanStack Table](https://tanstack.com/table) — Headless tables and datagrids. 🆓 📖
- [AG Grid](https://www.ag-grid.com/) — Feature-rich data grid. 💎 📖

<sub>[Browse chart and data table libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/charts/)</sub>

## Editors, canvases & niche components

- [Tiptap UI Components](https://tiptap.dev/ui-components) — Rich-text editor UI components. 💎 📋
- [Plate](https://platejs.org/) — Rich-text editor framework with shadcn UI. 🆓 📖 📋
- [BlockNote](https://www.blocknotejs.org/) — Notion-style block editor. 🆓 📖
- [Novel](https://novel.sh/) — Notion-style WYSIWYG editor with AI. 🆓 📖
- [tldraw](https://tldraw.dev/) — Infinite canvas SDK. 💎
- [Excalidraw](https://github.com/excalidraw/excalidraw) — Hand-drawn style whiteboard. 🆓 📖
- [React Flow](https://reactflow.dev/) — Node-based editors and diagrams. 💎 📖
- [Schedule-X](https://schedule-x.dev/) — Event calendar & scheduler. 💎 📖
- [Liveblocks UI](https://liveblocks.io/docs/api-reference/liveblocks-react-ui) — Ready-made comments and collaboration UI. 💎

<sub>[Browse rich-text editor and canvas components on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/editors/)</sub>

## Retro & stylised CSS

- [98.css](https://jdan.github.io/98.css/) — Windows 98 look in CSS. 🆓 📖
- [XP.css](https://botoxparty.github.io/XP.css/) — Windows XP look in CSS. 🆓 📖
- [7.css](https://khang-nd.github.io/7.css/) — Windows 7 look in CSS. 🆓 📖
- [NES.css](https://nostalgic-css.github.io/NES.css/) — 8-bit NES style. 🆓 📖
- [PaperCSS](https://www.getpapercss.com/) — Hand-drawn paper look. 🆓 📖
- [RPGUI](https://ronenness.github.io/RPGUI/) — RPG game-style UI. 🆓 📖
- [React95](https://react95.io/) — Windows 95 components for React. 🆓 📖
- [Arwes](https://github.com/arwes/arwes) — Futuristic sci-fi UI framework. 🆓 📖 ✨
- [augmented-ui](https://augmented-ui.com/) — Cyberpunk-style clipped borders in CSS. 🆓 📖

<sub>[Browse retro and stylized CSS frameworks on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/retro-css/)</sub>

## Animation & motion engines

- [Motion](https://motion.dev/) — Animation library for React, JS and Vue (formerly Framer Motion). 💎 📖 ✨
- [GSAP](https://gsap.com/) — Professional-grade JS animation platform, now free. 🆓 ✨
- [Anime.js](https://animejs.com/) — Lightweight JS animation engine. 🆓 📖 ✨
- [AutoAnimate](https://auto-animate.formkit.com/) — Zero-config drop-in animations. 🆓 📖 ✨
- [React Spring](https://www.react-spring.dev/) — Spring-physics animations for React. 🆓 📖 ✨
- [Lottie](https://lottie.airbnb.tech/) — After Effects animations on web, iOS, Android. 🆓 📖 ✨
- [Rive](https://rive.app/) — Interactive, state-machine-driven vector animations for every platform. 💎 ✨
- [React Three Fiber](https://r3f.docs.pmnd.rs/) — React renderer for Three.js. 🆓 📖 ✨

<sub>[Browse animation libraries for UI on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/animation/)</sub>

## Icons

- [Lucide](https://lucide.dev/) — Clean, consistent open-source icons. 🆓 📖
- [lucide-animated](https://lucide-animated.com/) — Animated Lucide icons. 🆓 📖 ✨
- [Heroicons](https://heroicons.com/) — Tailwind team's SVG icons. 🆓 📖
- [Phosphor](https://phosphoricons.com/) — Flexible icon family with 6 weights. 🆓 📖
- [Tabler Icons](https://tabler.io/icons) — 5000+ free SVG icons. 🆓 📖
- [Hugeicons](https://hugeicons.com/) — Large icon library. 💎
- [Iconify](https://iconify.design/) — One API for 200k+ icons from many sets. 🆓 📖
- [Simple Icons](https://simpleicons.org/) — Brand SVG icons. 🆓 📖
- [SVGL](https://svgl.app/) — Brand logos in SVG. 🆓 📖
- [SF Symbols](https://developer.apple.com/sf-symbols/) — Apple's icon system for its platforms. 🆓
- [Material Symbols](https://fonts.google.com/icons) — Google's variable icon font. 🆓 📖
- [Lordicon](https://lordicon.com/) — Animated icons. 💎 ✨

<sub>[Browse icon libraries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/icons/)</sub>

## Inspiration, galleries & other awesome lists

- [Component Gallery](https://component.gallery/) — Components across 90+ real design systems. 🆓
- [Codrops](https://tympanus.net/codrops/) — Experimental UI and creative web demos. 🆓 ✨
- [Mobbin](https://mobbin.com/) — Library of real mobile and web app screens. 💎
- [Refero](https://refero.design/) — Searchable reference of real product UI. 💎
- [Recent (formerly Godly)](https://recent.design/) — Curated web design inspiration. 🆓
- [awesome-react-components](https://github.com/brillout/awesome-react-components) — Curated React components list. 🆓 📖
- [awesome-vue](https://github.com/vuejs/awesome-vue) — Curated Vue list. 🆓 📖
- [awesome-svelte](https://github.com/TheComputerM/awesome-svelte) — Curated Svelte list. 🆓 📖
- [awesome-angular](https://github.com/PatrickJS/awesome-angular) — Curated Angular list. 🆓 📖
- [awesome-ui-libraries](https://github.com/dalisoft/awesome-ui-libraries) — Curated UI libraries across frameworks. 🆓 📖

<sub>[Browse UI inspiration galleries on the website →](https://nilkanthdesai76.github.io/awesome-ui-component-libraries/inspiration/)</sub>

## FAQ

### What is the best animated React component library?

For landing pages, Magic UI, Aceternity UI and React Bits are the most popular free options. For animation inside product UI, Animate UI, Motion Primitives and SmoothUI add motion to shadcn/ui-style controls. Hairline UI focuses on refined micro-interactions.

### What are the best SwiftUI component libraries?

SwiftPieces offers single-file animated SwiftUI components you copy into your project. Pow adds effects and transitions, SwiftUIX fills gaps in SwiftUI, and ComponentsKit provides a customisable component set.

### Is there a shadcn/ui for Vue, Svelte, Angular, Flutter or React Native?

Yes: shadcn-vue (Vue), shadcn-svelte (Svelte), spartan/ui and Zard UI (Angular), solid-ui (SolidJS), shadcn_ui and Forui (Flutter), React Native Reusables (React Native), RustForWeb shadcn-ui (Leptos/Yew), shadcn-templ (Go templ), RubyUI (Ruby) and SaladUI (Phoenix LiveView).

### What is a copy-paste component library?

Instead of installing a package, you copy each component's source into your project (often via a CLI such as `npx shadcn add`). You own and can edit the code. shadcn/ui popularised the model; entries marked 📋 in this list follow it.

### What are the best Jetpack Compose and Compose Multiplatform UI libraries?

Material 3 for Compose is the official set. Compose Unstyled and Composables UI give accessible unstyled or prestyled building blocks, Compose Cupertino provides iOS-style widgets, and Haze adds glass blur effects.

### What are the best headless UI libraries?

Radix Primitives, Base UI and React Aria Components for React; Ark UI and Zag.js across React, Vue, Solid and Svelte; Reka UI for Vue; Bits UI and Melt UI for Svelte; Kobalte for Solid.

### Which UI libraries are free and open source?

Most entries in this list are free and open source (🆓 📖). Libraries marked 💎 have a free core plus a paid Pro tier, and 💰 means paid.

## Contributing

Entries live in [`scripts/data.py`](scripts/data.py). Add one there, run `python3 scripts/build.py` (regenerates this README, the JSON and the website), and open a pull request. ⭐ Star the repo if it helped you — it helps others find it.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

This list is released under CC0. Each linked library has its own license — check it before use.
