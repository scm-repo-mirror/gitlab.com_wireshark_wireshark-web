import styles from "./Homepage.module.scss";
import Accordion from "../Accordion/Accordion";

const DownloadSection: preact.FunctionComponent = () => {
  const accordionContent = {
      stableRelease: [
        {
          title: "Windows Installer (64-bit)",
          link: "",
        },
        {
          title: "Windows Installer (32-bit)",
          link: "",
        },
        {
          title: "Windows PortableApps® (64-bit)",
          link: ""
        },
        {
          title: "Windows PortableApps® (32-bit)",
          link: ""
        },
        {
          title: "macOS Arm 64-bit .dmg",
          link: ""
        },
        {
          title: "macOS Intel 64-bit .dmg",
          link: ""
        },
        {
          title: "Source Code",
          link: ""
        }
    ],
    oldStableRelease: [
        {
            title: "Windows Installer (64-bit)",
            link: "",
        },
        {
            title: "Windows Installer (32-bit)",
            link: "",
        },
        {
            title: "Windows PortableApps® (32-bit)",
            link: ""
        },
        {
            title: "macOS Intel 64-bit .dmg",
            link: ""
        },
        {
          title: "Source Code",
          link: ""
        }
    ],
    developmentRelease: [
        {
            title: "Windows Installer (64-bit)",
            link: "",
        },
        {
            title: "Windows Installer (32-bit)",
            link: "",
        },
        {
            title: "macOS Arm 64-bit .dmg",
            link: ""
        },
        {
            title: "macOS Intel 64-bit .dmg",
            link: ""
        },
        {
          title: "Source Code",
          link: ""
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
    <section id={styles.download}>
      <h1>Download Wireshark</h1>
      <div className={styles.downloadAccordion}>
        <Accordion title="Stable Release" content={accordionContent.stableRelease} />
        <Accordion title="Old Stable Release" content={accordionContent.oldStableRelease} />
        <Accordion title="Development Release" content={accordionContent.developmentRelease} />
        <Accordion title="Documentation" content={accordionContent.documentation} />
      </div>
      <p>More downloads and documentation can be found on the <a href="/downloads">downloads page</a>.</p>
    </section>
  );
};

export default DownloadSection;
