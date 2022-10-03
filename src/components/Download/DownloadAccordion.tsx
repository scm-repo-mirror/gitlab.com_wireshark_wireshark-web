import Accordion from "../Accordion/Accordion";
import styles from "./Download.module.scss"

const APPLE_LOGO_PATH = "icons/phosphor/apple-logo.svg"
const WINDOWS_LOGO_PATH = "icons/phosphor/windows-logo.svg"
const CODE_ICON_PATH = "icons/phosphor/code-black.svg"

const DownloadAccordion: preact.FunctionComponent = () => {
    const accordionContent = {
        stableRelease: [
          {
            title: "Windows Installer (64-bit)",
            link: "",
            icon: WINDOWS_LOGO_PATH
          },
          {
            title: "Windows Installer (32-bit)",
            link: "",
            icon: WINDOWS_LOGO_PATH
          },
          {
            title: "Windows PortableApps® (64-bit)",
            link: "",
            icon: WINDOWS_LOGO_PATH
          },
          {
            title: "Windows PortableApps® (32-bit)",
            link: "",
            icon: WINDOWS_LOGO_PATH
          },
          {
            title: "macOS Arm 64-bit .dmg",
            link: "",
            icon: APPLE_LOGO_PATH
          },
          {
            title: "macOS Intel 64-bit .dmg",
            link: "",
            icon: APPLE_LOGO_PATH
          },
          {
            title: "Source Code",
            link: "",
            icon: CODE_ICON_PATH
          }
      ],
      oldStableRelease: [
          {
              title: "Windows Installer (64-bit)",
              link: "",
              icon: WINDOWS_LOGO_PATH
          },
          {
              title: "Windows Installer (32-bit)",
              link: "",
              icon: WINDOWS_LOGO_PATH
          },
          {
              title: "Windows PortableApps® (32-bit)",
              link: "",
              icon: WINDOWS_LOGO_PATH
          },
          {
              title: "macOS Intel 64-bit .dmg",
              link: "",
              icon: APPLE_LOGO_PATH
          },
          {
            title: "Source Code",
            link: "",
            icon: CODE_ICON_PATH
          }
      ],
      developmentRelease: [
          {
              title: "Windows Installer (64-bit)",
              link: "",
              icon: WINDOWS_LOGO_PATH
          },
          {
              title: "Windows Installer (32-bit)",
              link: "",
              icon: WINDOWS_LOGO_PATH
          },
          {
              title: "macOS Arm 64-bit .dmg",
              link: "",
              icon: APPLE_LOGO_PATH
          },
          {
              title: "macOS Intel 64-bit .dmg",
              link: "",
              icon: APPLE_LOGO_PATH
          },
          {
            title: "Source Code",
            link: "",
            icon: CODE_ICON_PATH
          }
      ],
      documentation: [
          {
              title: "Online (Multiple Pages)",
              link: ""
          },
          {
              title: "Online (Single Page)",
              link: ""
          },
          {
              title: "All Documentation",
              link: ""
          }
      ]
    };

    return (
        <div className={styles.downloadAccordion}>
            <Accordion title="Stable Release" content={accordionContent.stableRelease} />
            <Accordion title="Old Stable Release" content={accordionContent.oldStableRelease} />
            <Accordion title="Development Release" content={accordionContent.developmentRelease} />
            <Accordion title="Documentation" content={accordionContent.documentation} />
        </div>
    )
}

export default DownloadAccordion