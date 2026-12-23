# (section, subsection) -> list of (name, url, description, tags)
# tags: free, paid, freemium, oss, copy (copy-paste / CLI-owned source), anim (animation focused)
D = {}
def S(sec, items): D[sec] = items

S("Featured — micro-interaction showpieces", [
("Hairline UI","https://hairlineui.com/","265+ refined React micro-interaction components (lens bars, liquid tabs, slide to send, signature pad…). shadcn/ui-compatible, canvas-based charts.","freemium copy anim"),
("SwiftPieces","https://swiftpieces.com/components","120 single-file SwiftUI components with motion, haptics and Liquid Glass. Copy a file or `npx swiftpieces add`.","freemium copy anim"),
])

S("React — Animated & micro-interaction libraries", [
("Magic UI","https://magicui.design/","150+ free animated components for landing pages, built on React, Tailwind and Motion.","freemium oss copy anim"),
("Aceternity UI","https://ui.aceternity.com/","Eye-catching animated sections and effects (spotlights, beams, 3D cards).","freemium copy anim"),
("React Bits","https://reactbits.dev/","Large collection of animated text, backgrounds and components, installable via the shadcn CLI or jsrepo.","free oss copy anim"),
("Animate UI","https://animate-ui.com/","Animated versions of shadcn/ui primitives (dialogs, tabs, accordions, tooltips).","free oss copy anim"),
("Motion Primitives","https://motion-primitives.com/","Focused, composable transitions and micro-interactions built with Motion.","freemium oss copy anim"),
("Cult UI","https://www.cult-ui.com/","Animated shadcn components plus AI patterns and blocks.","freemium oss copy anim"),
("Kokonut UI","https://kokonutui.com/","Modern animated components with an accessibility focus.","freemium oss copy anim"),
("SmoothUI","https://smoothui.dev/","Polished animated components, blocks and templates using CSS and Motion.","free oss copy anim"),
("Skiper UI","https://skiper-ui.com/","Uncommon, animation-heavy components on top of shadcn/ui.","freemium copy anim"),
("Animata","https://animata.design/","Hand-crafted interaction animations and effects to copy-paste.","free oss copy anim"),
("Eldora UI","https://www.eldoraui.site/","Animated components and templates on React, Tailwind and Motion.","free oss copy anim"),
("Fancy Components","https://www.fancycomponents.dev/","Playful, experimental components and text effects.","free oss copy anim"),
("uselayouts","https://uselayouts.com/","Motion + Tailwind components (haptic buttons, 3D book, secret folder).","free copy anim"),
("UI Layouts","https://www.ui-layouts.com/","Animated components, effects and design resources.","freemium copy anim"),
("Cursify","https://cursify.ui-layouts.com/","Animated custom cursor effects for React.","free copy anim"),
("hover.dev","https://www.hover.dev/","Animated Tailwind + Motion components focused on hover and interaction.","freemium copy anim"),
("BadtzUI","https://www.badtz-ui.com/","Animated components and visual effects.","freemium copy anim"),
("Rare UI","https://www.rareui.com/","shadcn-installable animated components.","free copy anim"),
("unlumen UI","https://ui.unlumen.com/","Playful, distinctive interaction components.","free copy anim"),
("Hexta UI","https://hextaui.com/","Modern components and blocks with subtle motion.","free oss copy"),
("Componentry","https://componentry.dev/","Animated React components built with Tailwind, TypeScript and Motion.","freemium copy anim"),
("Indie UI","https://ui.indie-starter.dev/","Animated components for indie products.","free oss copy anim"),
("Devl","https://www.devl.dev/","Creative interactive components.","free copy anim"),
("PaceUI","https://paceui.com/","Animated components and blocks built with GSAP and Motion.","free copy anim"),
("Luxe","https://luxeui.com/","Premium-feel animated components.","free copy anim"),
("Watermelon UI","https://ui.watermelon.sh/","Animated components and blocks for product UIs.","free copy anim"),
("Spectrum UI","https://ui.spectrumhq.in/","Animated shadcn-style components.","free copy anim"),
("Build UI Recipes","https://buildui.com/recipes","Recipes for interactive UI with Motion by Sam Selikoff & Ryan Toronto.","freemium anim"),
("21st.dev","https://21st.dev/","Community marketplace/registry of React + Tailwind components, installable via shadcn CLI.","freemium copy"),
("Number Flow","https://number-flow.barvian.me/","Animated number transitions (React, Vue, Svelte).","free oss anim"),
("Sonner","https://sonner.emilkowal.ski/","Opinionated, beautifully animated toast component.","free oss anim"),
("Vaul","https://vaul.emilkowal.ski/","Unstyled drawer component with native-feeling drag.","free oss anim"),
("cmdk","https://github.com/dip/cmdk","Fast, composable command menu.","free oss"),
("Swapy","https://swapy.tahazsh.com/","Framework-agnostic drag-to-swap layouts.","free oss anim"),
("Input OTP","https://input-otp.rodz.dev/","Accessible one-time-password input.","free oss"),
("React Wheel Picker","https://react-wheel-picker.chanhdai.com/","iOS-style wheel picker for React.","free oss"),
])

S("React — shadcn/ui ecosystem", [
("shadcn/ui","https://ui.shadcn.com/","The copy-paste component system that started it all; also a registry protocol and CLI.","free oss copy"),
("shadcn Registry Directory","https://ui.shadcn.com/docs/directory","Official directory of third-party shadcn registries.","free"),
("coss ui (formerly Origin UI)","https://coss.com/ui","Hundreds of polished application components and variants.","free oss copy"),
("Kibo UI","https://www.kibo-ui.com/","Advanced composable components (kanban, gantt, editors) for shadcn.","free oss copy"),
("Dice UI","https://diceui.com/","Accessible, polished app controls (sortable, tags input, mention…).","free oss copy"),
("Intent UI","https://intentui.com/","Accessible components built on React Aria + Tailwind.","freemium oss copy"),
("ReUI","https://reui.io/","Components and blocks extending shadcn/ui.","free oss copy"),
("Shadcn Studio","https://shadcnstudio.com/","Components, blocks, themes and a theme generator.","freemium copy"),
("shadcn.io","https://www.shadcn.io/","Large collection of shadcn components, blocks and templates.","freemium copy"),
("Shadcn Space","https://shadcnspace.com/","Components and blocks for shadcn projects.","freemium copy"),
("tweakcn","https://tweakcn.com/","Visual theme editor for shadcn/ui.","free oss"),
("Myna UI","https://mynaui.com/","Components and icons for shadcn/ui.","free oss copy"),
("Jolly UI","https://github.com/jolbol1/jolly-ui","shadcn/ui-style components built on React Aria.","free oss copy"),
("Neobrutalism Components","https://neobrutalism.dev/","Neobrutalist-styled shadcn components.","free oss copy"),
("8bitcn","https://www.8bitcn.com/","Retro 8-bit styled shadcn components.","free oss copy"),
("Optics","https://optics.agusmayol.com.ar/","Design system layer on top of shadcn/ui.","free oss copy"),
("Stepperize","https://stepperize.vercel.app/","Type-safe stepper library with shadcn components.","free oss"),
("Emblor","https://github.com/JaleelB/emblor","Tag input component for shadcn/ui.","free oss copy"),
("Credenza","https://github.com/redpangilinan/credenza","Responsive dialog/drawer for shadcn/ui.","free oss copy"),
("shadcn/ui expansions","https://github.com/hsuanyi-chou/shadcn-ui-expansions","Extra components (multi-select, datetime picker, loading button…).","free oss copy"),
("tablecn","https://github.com/sadmann7/tablecn","Server-side data table with filtering and sorting.","free oss copy"),
("OpenStatus data-table-filters","https://github.com/openstatusHQ/data-table-filters","Data table with advanced filter UI.","free oss copy"),
("mapcn","https://www.mapcn.dev/","Map components for shadcn.","free oss copy"),
("audio/ui","https://www.audio-ui.dev/","Audio-player and audio UI components.","free oss copy"),
("Trophy UI","https://ui.trophy.so/","Gamification components (achievements, streaks, leaderboards).","free oss copy"),
("BillingSDK","https://billingsdk.com/","Pricing, subscription and billing UI components.","free oss copy"),
("Supabase Library","https://supabase.com/library","shadcn-based blocks for auth, storage and realtime, wired to Supabase.","free oss copy"),
("Awesome shadcn/ui","https://github.com/birobirobiro/awesome-shadcn-ui","Huge curated list of shadcn-related projects.","free oss"),
])

S("React — Complete component libraries & design systems", [
("MUI (Material UI)","https://mui.com/","The most popular Material Design implementation for React.","freemium oss"),
("Mantine","https://mantine.dev/","100+ components and 50+ hooks, fully featured.","free oss"),
("Chakra UI","https://chakra-ui.com/","Accessible, themeable component library.","free oss"),
("HeroUI (formerly NextUI)","https://heroui.com/","Beautiful Tailwind-based components with built-in motion.","free oss"),
("Ant Design","https://ant.design/","Enterprise design system with a huge component set.","free oss"),
("Arco Design","https://arco.design/react/en-US/","ByteDance's enterprise design system.","free oss"),
("Semi Design","https://semi.design/en-US/","Design system from ByteDance/Douyin with design-to-code tooling.","free oss"),
("Blueprint","https://blueprintjs.com/","Toolkit for dense desktop-style web apps (Palantir).","free oss"),
("Fluent UI React","https://github.com/microsoft/fluentui","Microsoft's Fluent 2 design system for React.","free oss"),
("Carbon","https://carbondesignsystem.com/","IBM's open-source design system.","free oss"),
("Primer","https://primer.style/","GitHub's design system.","free oss"),
("PrimeReact","https://primereact.dev/","80+ components with themes and a designer.","freemium oss"),
("React Spectrum","https://react-spectrum.adobe.com/","Adobe's design system implementation.","free oss"),
("Elastic UI","https://eui.elastic.co/","Elastic's design system for data-heavy apps.","free oss"),
("Radix Themes","https://www.radix-ui.com/themes","Pre-styled components on Radix Primitives.","free oss"),
("Park UI","https://park-ui.com/","Beautiful components built on Ark UI + Panda CSS.","free oss copy"),
("Untitled UI React","https://www.untitledui.com/react","Large open React component library matching the Untitled UI Figma kit.","freemium oss copy"),
("Grommet","https://v2.grommet.io/","Accessible, responsive component library.","free oss"),
("Tremor","https://www.tremor.so/","Components for charts and dashboards.","free oss copy"),
])

S("Headless / unstyled primitives", [
("Radix Primitives","https://www.radix-ui.com/primitives","Unstyled, accessible React primitives.","free oss"),
("Base UI","https://base-ui.com/","Unstyled components from the Radix, Floating UI and MUI teams.","free oss"),
("React Aria Components","https://react-aria.adobe.com/","Adobe's accessible behaviour + unstyled components.","free oss"),
("Headless UI","https://headlessui.com/","Unstyled components by the Tailwind team (React & Vue).","free oss"),
("Ark UI","https://ark-ui.com/","Headless components for React, Vue, Solid and Svelte.","free oss"),
("Zag.js","https://zagjs.com/","Framework-agnostic UI state machines powering Ark UI.","free oss"),
("Ariakit","https://ariakit.com/","Accessible low-level React components.","free oss"),
("Floating UI","https://floating-ui.com/","Positioning engine for tooltips, popovers and dropdowns.","free oss"),
])

S("Blocks, sections & templates", [
("Tailwind Plus","https://tailwindcss.com/plus","Official Tailwind components, blocks and templates.","paid"),
("shadcnblocks","https://www.shadcnblocks.com/","Hundreds of shadcn blocks for marketing sites and apps.","freemium copy"),
("Tailark","https://tailark.com/","Marketing blocks for shadcn/ui.","freemium copy"),
("Launch UI","https://www.launchuicomponents.com/","Landing-page components and templates.","freemium oss copy"),
("Blocks.so","https://blocks.so/","Free shadcn blocks for apps and dashboards.","free oss copy"),
("Mvpblocks","https://blocks.mvp-subha.me/","Ready-made blocks to ship MVPs fast.","free oss copy"),
("Page UI","https://pageui.shipixen.com/","Landing-page components for React.","free oss copy"),
("Efferd","https://efferd.com/","Blocks and templates for modern sites.","freemium copy"),
])

S("Tailwind CSS & plain HTML/CSS (framework-agnostic)", [
("daisyUI","https://daisyui.com/","Most popular Tailwind component plugin; semantic class names, many themes.","free oss"),
("Flowbite","https://flowbite.com/","Tailwind components with React, Vue, Svelte, Angular ports.","freemium oss"),
("Preline UI","https://preline.co/","Large Tailwind component library and plugins.","freemium oss"),
("HyperUI","https://www.hyperui.dev/","Free Tailwind components for apps and marketing.","free oss copy"),
("Uiverse","https://uiverse.io/","Community-made HTML/CSS and Tailwind elements — thousands of buttons, loaders, toggles.","free oss copy anim"),
("Meraki UI","https://merakiui.com/","Tailwind components with RTL support.","free oss copy"),
("Float UI","https://floatui.com/","Tailwind components and templates.","free oss copy"),
("Mamba UI","https://mambaui.com/","Free Tailwind components and templates.","free oss copy"),
("Sailboat UI","https://sailboatui.com/","Tailwind components library.","free oss copy"),
("Wind UI","https://wind-ui.com/","Tailwind components with accessibility focus.","freemium copy"),
("FlyonUI","https://flyonui.com/","Tailwind component library with semantic classes and JS plugins.","freemium oss"),
("Franken UI","https://franken-ui.dev/","HTML-first shadcn-style components (UIkit-based).","free oss copy"),
("Basecoat","https://basecoatui.com/","shadcn/ui look with plain HTML + Tailwind, no React.","free oss copy"),
("Pines","https://devdojo.com/pines","Alpine.js + Tailwind UI library.","free oss copy"),
("Penguin UI","https://www.penguinui.com/","Alpine.js + Tailwind components.","freemium copy"),
("Pico CSS","https://picocss.com/","Minimal CSS framework for semantic HTML.","free oss"),
("Beer CSS","https://www.beercss.com/","Material Design 3 in pure CSS.","free oss"),
("Bootstrap","https://getbootstrap.com/","The classic HTML/CSS/JS component framework.","free oss"),
("Bulma","https://bulma.io/","Modern CSS framework based on Flexbox.","free oss"),
])

S("Vue & Nuxt", [
("shadcn-vue","https://www.shadcn-vue.com/","Vue port of shadcn/ui.","free oss copy"),
("Inspira UI","https://inspira-ui.com/","Animated Vue/Nuxt components (Aceternity + Magic UI style).","free oss copy anim"),
("Vue Bits","https://vue-bits.dev/","Animated Vue components (React Bits port).","free oss copy anim"),
("Nuxt UI","https://ui.nuxt.com/","Official Nuxt component library built on Reka UI + Tailwind.","free oss"),
("Reka UI","https://reka-ui.com/","Headless Vue primitives (formerly Radix Vue).","free oss"),
("PrimeVue","https://primevue.dev/","Comprehensive Vue component suite.","freemium oss"),
("Vuetify","https://vuetifyjs.com/","Material Design framework for Vue.","free oss"),
("Quasar","https://quasar.dev/","Vue framework for web, mobile and desktop with many components.","free oss"),
("Naive UI","https://www.naiveui.com/","Fully-typed Vue 3 component library.","free oss"),
("Element Plus","https://element-plus.org/","Vue 3 desktop UI library.","free oss"),
("Ant Design Vue","https://antdv.com/","Ant Design for Vue.","free oss"),
])

S("Svelte", [
("shadcn-svelte","https://www.shadcn-svelte.com/","Svelte port of shadcn/ui.","free oss copy"),
("Bits UI","https://www.bits-ui.com/","Headless Svelte components.","free oss"),
("Melt UI","https://melt-ui.com/","Svelte headless builders.","free oss"),
("Skeleton","https://www.skeleton.dev/","Adaptive design system for Svelte and Tailwind.","free oss"),
("Flowbite Svelte","https://flowbite-svelte.com/","Flowbite components for Svelte.","free oss"),
("Svelte Animations","https://animation-svelte.vercel.app/","Magic UI / Aceternity-style animated components for Svelte.","free oss copy anim"),
("Svelte UX","https://svelte-ux.techniq.dev/","Large collection of Svelte components and utilities.","free oss"),
])

S("Angular", [
("Angular Material","https://material.angular.dev/","Official Material Design components and the CDK.","free oss"),
("spartan/ui","https://www.spartan.ng/","shadcn-style copy-paste components for Angular.","free oss copy"),
("Zard UI","https://zardui.com/","shadcn/ui-inspired components for Angular.","free oss copy"),
("PrimeNG","https://primeng.dev/","Large Angular component suite.","freemium oss"),
("NG-ZORRO","https://ng.ant.design/","Ant Design for Angular.","free oss"),
("Taiga UI","https://taiga-ui.dev/","Rich Angular UI kit.","free oss"),
("Clarity","https://clarity.design/","VMware's design system.","free oss"),
])

S("SolidJS", [
("Kobalte","https://kobalte.dev/","Accessible headless components for Solid.","free oss"),
("Corvu","https://corvu.dev/","Unstyled, accessible Solid primitives.","free oss"),
("solid-ui","https://www.solid-ui.com/","Port of shadcn/ui for Solid.","free oss copy"),
("shadcn-solid","https://shadcn-solid.com/","Community shadcn/ui port for Solid.","free oss copy"),
("SUID","https://suid.dev/","Material UI port for Solid.","free oss"),
])

S("Web Components (any framework)", [
("Web Awesome","https://webawesome.com/","Successor to Shoelace — framework-agnostic web components.","freemium oss"),
("Shoelace","https://shoelace.style/","Forward-thinking library of web components.","free oss"),
("Ionic","https://ionicframework.com/docs/components","Mobile-first web components for hybrid apps.","free oss"),
("Material Web","https://material-web.dev/","Google's Material 3 web components.","free oss"),
("Spectrum Web Components","https://opensource.adobe.com/spectrum-web-components/","Adobe Spectrum as web components.","free oss"),
("Fluent UI Web Components","https://github.com/microsoft/fluentui/tree/master/packages/web-components","Microsoft Fluent as web components.","free oss"),
("Vaadin","https://vaadin.com/components","Business-app web components.","freemium oss"),
("Lion","https://lion.js.org/","White-label, accessible web components by ING.","free oss"),
("Wired Elements","https://wiredjs.com/","Hand-drawn sketchy web components.","free oss"),
])

S("iOS — SwiftUI", [
("SwiftPieces","https://swiftpieces.com/","Single-file animated SwiftUI components (see Featured).","freemium copy anim"),
("Pow","https://github.com/EmergeTools/Pow","Delightful SwiftUI effects and transitions.","free oss anim"),
("SwiftUIX","https://github.com/SwiftUIX/SwiftUIX","Fills the gaps in SwiftUI with extra views and APIs.","free oss"),
("ComponentsKit","https://github.com/componentskit/ComponentsKit","Customisable SwiftUI & UIKit component library.","free oss"),
("VComponents","https://github.com/VakhoKontridze/VComponents","Reusable SwiftUI components.","free oss"),
("SwiftUI Catalog","https://github.com/barbaramartina/swiftuicatalog","Catalog of SwiftUI components, modifiers and effects.","free oss copy"),
("Open SwiftUI Animations","https://github.com/amosgyamfi/open-swiftui-animations","Pure SwiftUI animation recipes.","free oss copy anim"),
("Inferno","https://github.com/twostraws/Inferno","Metal shaders for SwiftUI.","free oss anim"),
("Vortex","https://github.com/twostraws/Vortex","High-performance particle effects for SwiftUI.","free oss anim"),
("Exyte","https://github.com/exyte","Many polished SwiftUI libs (PopupView, Chat, ActivityIndicatorView…).","free oss anim"),
("ConfettiSwiftUI","https://github.com/simibac/ConfettiSwiftUI","Confetti animations.","free oss anim"),
("SwiftUI Introspect","https://github.com/siteline/swiftui-introspect","Access the underlying UIKit/AppKit views.","free oss"),
])

S("Android & Kotlin — Jetpack Compose / Compose Multiplatform", [
("Material 3 for Compose","https://developer.android.com/develop/ui/compose/designsystems/material3","Official Material 3 components.","free oss"),
("Compose Unstyled","https://composeunstyled.com/","Unstyled, accessible building blocks for Compose Multiplatform.","free oss"),
("Composables","https://composables.com/","Component libraries and tools for Compose (Composables UI, Icons).","freemium"),
("Compose Cupertino","https://github.com/alexzhirkevich/compose-cupertino","iOS-style widgets for Compose Multiplatform.","free oss"),
("Haze","https://github.com/chrisbanes/haze","Glassmorphism / background blur for Compose.","free oss anim"),
("Orbital","https://github.com/skydoves/Orbital","Shared-element and multi-layout animations.","free oss anim"),
("Compose Shimmer","https://github.com/valentinilk/compose-shimmer","Shimmer loading effect.","free oss anim"),
("Calf","https://github.com/MohamedRejeb/Calf","Adaptive Material/Cupertino UI for Compose Multiplatform.","free oss"),
("Miuix","https://github.com/YuKongA/Miuix","Xiaomi HyperOS-style Compose Multiplatform UI.","free oss"),
("Awesome Jetpack Compose","https://github.com/jetpack-compose/jetpack-compose-awesome","Curated list of Compose libraries.","free oss"),
("Kui","https://kui.tszones.com","Compose Multiplatform components copied into your project as Kotlin source by one command, without Material.","free oss copy"),
])

S("Flutter", [
("shadcn_ui (flutter-shadcn-ui)","https://github.com/nank1ro/flutter-shadcn-ui","shadcn/ui ported to Flutter.","free oss"),
("shadcn_flutter","https://github.com/sunarya-thito/shadcn_flutter","Another shadcn-style suite with animation widgets.","free oss anim"),
("Forui","https://forui.dev/","Minimalistic, shadcn-inspired Flutter widgets.","free oss"),
("flutter_animate","https://pub.dev/packages/flutter_animate","Easy, chainable animations for any widget.","free oss anim"),
("GetWidget","https://pub.dev/packages/getwidget","1000+ prebuilt Flutter widgets.","free oss"),
("Mix","https://fluttermix.com/","Styling system and design-token toolkit for Flutter.","free oss"),
("fluent_ui","https://pub.dev/packages/fluent_ui","Windows Fluent design for Flutter.","free oss"),
("macos_ui","https://pub.dev/packages/macos_ui","macOS-style widgets for Flutter.","free oss"),
("Flutter Gems","https://fluttergems.dev/","Curated directory of Flutter packages by category.","free"),
("Awesome Flutter","https://github.com/Solido/awesome-flutter","Curated list of Flutter resources.","free oss"),
])

S("React Native / Expo", [
("React Native Reusables","https://reactnativereusables.com/","shadcn/ui for React Native.","free oss copy"),
("Tamagui","https://tamagui.dev/","Universal UI kit + optimising compiler for RN & web.","free oss"),
("gluestack UI","https://gluestack.io/","Copy-paste universal components (NativeBase successor).","free oss copy"),
("NativeWind","https://www.nativewind.dev/","Tailwind CSS for React Native.","free oss"),
("React Native Paper","https://reactnativepaper.com/","Material Design for React Native.","free oss"),
("Moti","https://moti.fyi/","Declarative animations powered by Reanimated.","free oss anim"),
("Reanimated","https://docs.swmansion.com/react-native-reanimated/","The animation engine for React Native.","free oss anim"),
("React Native Skia","https://wcandillon.github.io/react-native-skia/","High-performance 2D graphics for RN.","free oss anim"),
("Expo UI","https://docs.expo.dev/versions/latest/sdk/ui/","Native SwiftUI and Jetpack Compose components from React Native.","free oss"),
("React Native Elements","https://reactnativeelements.com/","Cross-platform UI toolkit.","free oss"),
("UI Kitten","https://akveo.github.io/react-native-ui-kitten/","Eva Design System for RN.","free oss"),
("AniUI","https://github.com/anishlp7/aniui","shadcn-inspired components for Expo with NativeWind.","free oss copy"),
("Awesome React Native","https://github.com/jondot/awesome-react-native","Curated list of RN resources.","free oss"),
])

S("Rust", [
("shadcn-ui (Rust For Web)","https://github.com/RustForWeb/shadcn-ui","shadcn/ui ported to Leptos and Yew.","free oss copy"),
("Dioxus Components","https://github.com/DioxusLabs/dioxus-components","Official accessible components for Dioxus.","free oss"),
("Thaw UI","https://github.com/thaw-ui/thaw","Fluent-style components for Leptos.","free oss"),
("gpui-component","https://github.com/longbridge/gpui-kit","Rich desktop components for GPUI (Zed's UI framework).","free oss"),
("egui","https://www.egui.rs/","Immediate-mode GUI for Rust, native and web.","free oss"),
("Iced","https://iced.rs/","Cross-platform Elm-inspired GUI library.","free oss"),
("Slint","https://slint.dev/","Declarative GUI toolkit for embedded, desktop and web.","freemium oss"),
("Ratatui","https://ratatui.rs/","Terminal UI library and widgets.","free oss"),
])

S(".NET — Blazor, MAUI, Avalonia, WPF", [
("MudBlazor","https://mudblazor.com/","Material Design components for Blazor.","free oss"),
("Fluent UI Blazor","https://www.fluentui-blazor.net/","Microsoft Fluent components for Blazor.","free oss"),
("Radzen Blazor","https://blazor.radzen.com/","90+ free Blazor components.","freemium oss"),
("Blazorise","https://blazorise.com/","Blazor components on multiple CSS frameworks.","freemium oss"),
("SukiUI","https://github.com/kikipoulet/SukiUI","Modern desktop UI theme and controls for Avalonia.","free oss"),
("Semi.Avalonia","https://github.com/irihitech/Semi.Avalonia","Semi Design for Avalonia.","free oss"),
("WPF UI","https://github.com/lepoco/wpfui","Fluent/Windows 11 controls for WPF.","free oss"),
("Material Design in XAML","https://github.com/MaterialDesignInXAML/MaterialDesignInXamlToolkit","Material Design for WPF.","free oss"),
(".NET MAUI Community Toolkit","https://github.com/CommunityToolkit/Maui","Extra controls and behaviours for MAUI.","free oss"),
])

S("Python", [
("NiceGUI","https://nicegui.io/","Python UI framework with Quasar-based components.","free oss"),
("Reflex","https://reflex.dev/","Full-stack web apps in pure Python with Radix-based components.","freemium oss"),
("Streamlit Components","https://streamlit.io/components","Community component gallery for Streamlit.","free oss"),
("Flet","https://flet.dev/","Flutter-powered UI for Python.","free oss"),
("Textual","https://textual.textualize.io/","Modern TUI framework with a widget gallery.","free oss"),
("CustomTkinter","https://github.com/TomSchimansky/CustomTkinter","Modern-looking Tkinter widgets.","free oss"),
])

S("Go, PHP, Ruby, Elixir (server-rendered)", [
("shadcn-templ (formerly templUI)","https://shadcn-templ.com/","shadcn-style components for Go templ.","free oss copy"),
("Fyne","https://fyne.io/","Cross-platform Go GUI toolkit.","free oss"),
("Bubble Tea / Bubbles","https://github.com/charmbracelet/bubbles","TUI components for Go (Charm).","free oss"),
("Flux UI","https://fluxui.dev/","Official Livewire component library for Laravel.","freemium"),
("Filament","https://filamentphp.com/","Laravel admin panel & form/table components.","free oss"),
("Mary UI","https://mary-ui.com/","Livewire components on daisyUI.","free oss"),
("RubyUI","https://rubyui.com/","shadcn-style components for Ruby / Phlex.","free oss copy"),
("Primer ViewComponents","https://github.com/primer/view_components","GitHub's Rails ViewComponents.","free oss"),
("SaladUI","https://salad-storybook.fly.dev/","shadcn/ui port for Phoenix LiveView.","free oss copy"),
("Petal Components","https://petal.build/components","Tailwind components for Phoenix.","free oss"),
])

S("AI & chat interfaces", [
("AI Elements","https://elements.ai-sdk.dev/","Vercel's shadcn-based components for AI apps (messages, reasoning, tools).","free oss copy"),
("assistant-ui","https://www.assistant-ui.com/","React primitives for ChatGPT-style interfaces.","free oss"),
("Prompt Kit","https://www.prompt-kit.com/","Components for AI chat and prompt inputs.","free oss copy"),
("ElevenLabs UI","https://ui.elevenlabs.io/","Voice and audio agent components (orbs, waveforms).","free oss copy anim"),
("LiveKit Agents UI","https://livekit.com/products/agents-ui","Components for realtime voice/video AI agents.","free oss"),
("CopilotKit","https://www.copilotkit.ai/","In-app AI copilot components.","freemium oss"),
("Lobe UI","https://ui.lobehub.com/","AI-focused React component library.","free oss"),
])

S("Data, charts & tables", [
("Recharts","https://recharts.github.io/","Composable React charts (powers shadcn charts).","free oss"),
("Nivo","https://nivo.rocks/","Rich data-viz components on D3.","free oss"),
("visx","https://visx.airbnb.tech/","Low-level visualisation primitives for React.","free oss"),
("Apache ECharts","https://echarts.apache.org/","Powerful charting library.","free oss"),
("Chart.js","https://www.chartjs.org/","Simple, flexible JS charts.","free oss"),
("Observable Plot","https://observablehq.com/plot/","Concise exploratory charts.","free oss"),
("Unovis","https://unovis.dev/","Framework-agnostic charts and maps.","free oss"),
("EvilCharts","https://evilcharts.com/","Animated, styled shadcn chart components.","free oss copy anim"),
("Bklit UI","https://bklit.com/","Analytics and chart components.","free oss"),
("TanStack Table","https://tanstack.com/table","Headless tables and datagrids.","free oss"),
("AG Grid","https://www.ag-grid.com/","Feature-rich data grid.","freemium oss"),
])

S("Editors, canvases & niche components", [
("Tiptap UI Components","https://tiptap.dev/ui-components","Rich-text editor UI components.","freemium copy"),
("Plate","https://platejs.org/","Rich-text editor framework with shadcn UI.","free oss copy"),
("BlockNote","https://www.blocknotejs.org/","Notion-style block editor.","free oss"),
("Novel","https://novel.sh/","Notion-style WYSIWYG editor with AI.","free oss"),
("tldraw","https://tldraw.dev/","Infinite canvas SDK.","freemium"),
("Excalidraw","https://github.com/excalidraw/excalidraw","Hand-drawn style whiteboard.","free oss"),
("React Flow","https://reactflow.dev/","Node-based editors and diagrams.","freemium oss"),
("Schedule-X","https://schedule-x.dev/","Event calendar & scheduler.","freemium oss"),
("Liveblocks UI","https://liveblocks.io/docs/api-reference/liveblocks-react-ui","Ready-made comments and collaboration UI.","freemium"),
])

S("Retro & stylised CSS", [
("98.css","https://jdan.github.io/98.css/","Windows 98 look in CSS.","free oss"),
("XP.css","https://botoxparty.github.io/XP.css/","Windows XP look in CSS.","free oss"),
("7.css","https://khang-nd.github.io/7.css/","Windows 7 look in CSS.","free oss"),
("NES.css","https://nostalgic-css.github.io/NES.css/","8-bit NES style.","free oss"),
("PaperCSS","https://www.getpapercss.com/","Hand-drawn paper look.","free oss"),
("RPGUI","https://ronenness.github.io/RPGUI/","RPG game-style UI.","free oss"),
("React95","https://react95.io/","Windows 95 components for React.","free oss"),
("Arwes","https://github.com/arwes/arwes","Futuristic sci-fi UI framework.","free oss anim"),
("augmented-ui","https://augmented-ui.com/","Cyberpunk-style clipped borders in CSS.","free oss"),
])

S("Animation & motion engines", [
("Motion","https://motion.dev/","Animation library for React, JS and Vue (formerly Framer Motion).","freemium oss anim"),
("GSAP","https://gsap.com/","Professional-grade JS animation platform, now free.","free anim"),
("Anime.js","https://animejs.com/","Lightweight JS animation engine.","free oss anim"),
("AutoAnimate","https://auto-animate.formkit.com/","Zero-config drop-in animations.","free oss anim"),
("React Spring","https://www.react-spring.dev/","Spring-physics animations for React.","free oss anim"),
("Lottie","https://lottie.airbnb.tech/","After Effects animations on web, iOS, Android.","free oss anim"),
("Rive","https://rive.app/","Interactive, state-machine-driven vector animations for every platform.","freemium anim"),
("React Three Fiber","https://r3f.docs.pmnd.rs/","React renderer for Three.js.","free oss anim"),
])

S("Icons", [
("Lucide","https://lucide.dev/","Clean, consistent open-source icons.","free oss"),
("lucide-animated","https://lucide-animated.com/","Animated Lucide icons.","free oss anim"),
("Heroicons","https://heroicons.com/","Tailwind team's SVG icons.","free oss"),
("Phosphor","https://phosphoricons.com/","Flexible icon family with 6 weights.","free oss"),
("Tabler Icons","https://tabler.io/icons","5000+ free SVG icons.","free oss"),
("Hugeicons","https://hugeicons.com/","Large icon library.","freemium"),
("Iconify","https://iconify.design/","One API for 200k+ icons from many sets.","free oss"),
("Simple Icons","https://simpleicons.org/","Brand SVG icons.","free oss"),
("SVGL","https://svgl.app/","Brand logos in SVG.","free oss"),
("SF Symbols","https://developer.apple.com/sf-symbols/","Apple's icon system for its platforms.","free"),
("Material Symbols","https://fonts.google.com/icons","Google's variable icon font.","free oss"),
("Lordicon","https://lordicon.com/","Animated icons.","freemium anim"),
])

S("Inspiration, galleries & other awesome lists", [
("Component Gallery","https://component.gallery/","Components across 90+ real design systems.","free"),
("Codrops","https://tympanus.net/codrops/","Experimental UI and creative web demos.","free anim"),
("Mobbin","https://mobbin.com/","Library of real mobile and web app screens.","freemium"),
("Refero","https://refero.design/","Searchable reference of real product UI.","freemium"),
("Recent (formerly Godly)","https://recent.design/","Curated web design inspiration.","free"),
("awesome-react-components","https://github.com/brillout/awesome-react-components","Curated React components list.","free oss"),
("awesome-vue","https://github.com/vuejs/awesome-vue","Curated Vue list.","free oss"),
("awesome-svelte","https://github.com/TheComputerM/awesome-svelte","Curated Svelte list.","free oss"),
("awesome-angular","https://github.com/PatrickJS/awesome-angular","Curated Angular list.","free oss"),
("awesome-ui-libraries","https://github.com/dalisoft/awesome-ui-libraries","Curated UI libraries across frameworks.","free oss"),
])

# Section -> (slug, SEO title keyword, quick picks)
META = {
"Featured — micro-interaction showpieces": ("featured","micro-interaction UI components",["Hairline UI","SwiftPieces"]),
"React — Animated & micro-interaction libraries": ("react-animated","animated React component libraries",["Magic UI","Aceternity UI","React Bits","Animate UI","Motion Primitives"]),
"React — shadcn/ui ecosystem": ("shadcn-ui","shadcn/ui component libraries and add-ons",["shadcn/ui","coss ui (formerly Origin UI)","Kibo UI","Dice UI"]),
"React — Complete component libraries & design systems": ("react","React component libraries and design systems",["MUI (Material UI)","Mantine","HeroUI (formerly NextUI)","Ant Design"]),
"Headless / unstyled primitives": ("headless","headless UI component libraries",["Radix Primitives","Base UI","React Aria Components","Ark UI"]),
"Blocks, sections & templates": ("blocks","UI blocks and templates",["shadcnblocks","Tailark","Launch UI"]),
"Tailwind CSS & plain HTML/CSS (framework-agnostic)": ("tailwind-css","Tailwind CSS component libraries",["daisyUI","Flowbite","Preline UI","HyperUI","Uiverse"]),
"Vue & Nuxt": ("vue","Vue and Nuxt component libraries",["shadcn-vue","Nuxt UI","Inspira UI","PrimeVue"]),
"Svelte": ("svelte","Svelte component libraries",["shadcn-svelte","Bits UI","Skeleton"]),
"Angular": ("angular","Angular component libraries",["Angular Material","spartan/ui","PrimeNG"]),
"SolidJS": ("solidjs","SolidJS component libraries",["Kobalte","solid-ui"]),
"Web Components (any framework)": ("web-components","Web Components libraries",["Web Awesome","Shoelace","Ionic"]),
"iOS — SwiftUI": ("swiftui","SwiftUI component libraries",["SwiftPieces","Pow","SwiftUIX","ComponentsKit"]),
"Android & Kotlin — Jetpack Compose / Compose Multiplatform": ("jetpack-compose","Jetpack Compose component libraries",["Material 3 for Compose","Compose Unstyled","Compose Cupertino","Haze"]),
"Flutter": ("flutter","Flutter UI component libraries",["shadcn_ui (flutter-shadcn-ui)","Forui","flutter_animate"]),
"React Native / Expo": ("react-native","React Native UI component libraries",["React Native Reusables","Tamagui","gluestack UI","Moti"]),
"Rust": ("rust","Rust UI component libraries",["shadcn-ui (Rust For Web)","Dioxus Components","egui","Slint"]),
".NET — Blazor, MAUI, Avalonia, WPF": ("dotnet","Blazor and .NET UI component libraries",["MudBlazor","Fluent UI Blazor","SukiUI"]),
"Python": ("python","Python UI component libraries",["NiceGUI","Reflex","Flet"]),
"Go, PHP, Ruby, Elixir (server-rendered)": ("server-rendered","Go, Laravel, Rails and Phoenix UI component libraries",["shadcn-templ (formerly templUI)","Flux UI","RubyUI","SaladUI"]),
"AI & chat interfaces": ("ai-chat","AI chat UI component libraries",["AI Elements","assistant-ui","Prompt Kit"]),
"Data, charts & tables": ("charts","chart and data table libraries",["Recharts","Apache ECharts","TanStack Table"]),
"Editors, canvases & niche components": ("editors","rich-text editor and canvas components",["Tiptap UI Components","Plate","tldraw","React Flow"]),
"Retro & stylised CSS": ("retro-css","retro and stylized CSS frameworks",["98.css","NES.css","React95"]),
"Animation & motion engines": ("animation","animation libraries for UI",["Motion","GSAP","Rive","Lottie"]),
"Icons": ("icons","icon libraries",["Lucide","Phosphor","Tabler Icons","Iconify"]),
"Inspiration, galleries & other awesome lists": ("inspiration","UI inspiration galleries",["Component Gallery","Mobbin","Refero"]),
}

FAQ = [
("What is the best animated React component library?",
 "For landing pages, Magic UI, Aceternity UI and React Bits are the most popular free options. For animation inside product UI, Animate UI, Motion Primitives and SmoothUI add motion to shadcn/ui-style controls. Hairline UI focuses on refined micro-interactions."),
("What are the best SwiftUI component libraries?",
 "SwiftPieces offers single-file animated SwiftUI components you copy into your project. Pow adds effects and transitions, SwiftUIX fills gaps in SwiftUI, and ComponentsKit provides a customisable component set."),
("Is there a shadcn/ui for Vue, Svelte, Angular, Flutter or React Native?",
 "Yes: shadcn-vue (Vue), shadcn-svelte (Svelte), spartan/ui and Zard UI (Angular), solid-ui (SolidJS), shadcn_ui and Forui (Flutter), React Native Reusables (React Native), RustForWeb shadcn-ui (Leptos/Yew), shadcn-templ (Go templ), RubyUI (Ruby) and SaladUI (Phoenix LiveView)."),
("What is a copy-paste component library?",
 "Instead of installing a package, you copy each component's source into your project (often via a CLI such as `npx shadcn add`). You own and can edit the code. shadcn/ui popularised the model; entries marked 📋 in this list follow it."),
("What are the best Jetpack Compose and Compose Multiplatform UI libraries?",
 "Material 3 for Compose is the official set. Compose Unstyled and Composables UI give accessible unstyled or prestyled building blocks, Compose Cupertino provides iOS-style widgets, and Haze adds glass blur effects."),
("What are the best headless UI libraries?",
 "Radix Primitives, Base UI and React Aria Components for React; Ark UI and Zag.js across React, Vue, Solid and Svelte; Reka UI for Vue; Bits UI and Melt UI for Svelte; Kobalte for Solid."),
("Which UI libraries are free and open source?",
 "Most entries in this list are free and open source (🆓 📖). Libraries marked 💎 have a free core plus a paid Pro tier, and 💰 means paid."),
]
