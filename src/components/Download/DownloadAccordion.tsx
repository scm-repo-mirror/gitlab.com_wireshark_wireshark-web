import Accordion from "../Accordion/Accordion";
import styles from "./Download.module.scss";
import versions from "./Versions.json";

const APPLE_LOGO_PATH = "icons/phosphor/apple-logo.svg";
const WINDOWS_LOGO_PATH = "icons/phosphor/windows-logo.svg";
const CODE_ICON_PATH = "icons/phosphor/code-black.svg";

function weighted_random_location(locations) {
  for (var i = 0; i < locations.length; i++) {
    total_weight += locations[i]['weight'];
  }
  rand_weight = Math.floor(total_weight * Math.random());

  for (i = 0; i < locations.length; i++) {
    cur_weight += locations[i]['weight'];

    if (cur_weight > rand_weight) {
      break;
    }
  }

  return locations[i];
}

const DownloadAccordion: preact.FunctionComponent = () => {
  // Set a default download prefix, then update it via /mirrors.json.
  // XXX Updating on the client side doesn't work.
  var download_prefix = versions.download_prefix;

  try {
    var wr_loc = weighted_random_location(mirrors.locations);
    download_prefix = wr_loc['url'];
    console.log("== dp: " + download_prefix);
  } catch(error) {};

  const accordionContent = {
    stableRelease: [
      {
        title: "Windows Installer (64-bit)",
        link: download_prefix + "/win64/Wireshark-win64-" + versions.stable + ".exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "Windows PortableApps® (64-bit)",
        link: download_prefix + "/win64/WiresharkPortable64_" + versions.stable + ".paf.exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "macOS Arm 64-bit.dmg",
        link: download_prefix + "/osx/Wireshark%20" + versions.stable + "%20Arm%2064.dmg",
        icon: APPLE_LOGO_PATH,
      },
      {
        title: "macOS Intel 64-bit.dmg",
        link: download_prefix + "/osx/Wireshark%20" + versions.stable + "%20Intel%2064.dmg",
        icon: APPLE_LOGO_PATH,
      },
      {
        title: "Source Code",
        link: download_prefix + "/src/wireshark-" + versions.stable + ".tar.xz",
        icon: CODE_ICON_PATH,
      },
    ],
    oldStableRelease: [
      {
        title: "Windows Installer (64-bit)",
        link: download_prefix + "/win64/Wireshark-win64-" + versions.oldstable + ".exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "Windows PortableApps® (64-bit)",
        link: download_prefix + "/win64/WiresharkPortable64_" + versions.oldstable + ".paf.exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "Windows Installer (32-bit)",
        link: download_prefix + "/win32/Wireshark-win32-" + versions.oldstable + ".exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "Windows PortableApps® (32-bit)",
        link: versions.download_prefix + "/win32/WiresharkPortable32_" + versions.oldstable + ".paf.exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "macOS Arm 64-bit.dmg",
        link: download_prefix + "/osx/Wireshark%20" + versions.oldstable + "%20Arm%2064.dmg",
        icon: APPLE_LOGO_PATH,
      },
      {
        title: "macOS Intel 64-bit.dmg",
        link: download_prefix + "/osx/Wireshark%20" + versions.oldstable + "%20Intel%2064.dmg",
        icon: APPLE_LOGO_PATH,
      },
      {
        title: "Source Code",
        link: download_prefix + "/src/wireshark-" + versions.oldstable + ".tar.xz",
        icon: CODE_ICON_PATH,
      },
    ],
    developmentRelease: [
      {
        title: "Windows Installer (64-bit)",
        link: download_prefix + "/win64/Wireshark-win64-" + versions.development + ".exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "Windows PortableApps® (64-bit)",
        link: download_prefix + "/win64/WiresharkPortable64_" + versions.development + ".paf.exe",
        icon: WINDOWS_LOGO_PATH,
      },
      {
        title: "macOS Arm 64-bit.dmg",
        link: download_prefix + "/osx/Wireshark%20" + versions.development + "%20Arm%2064.dmg",
        icon: APPLE_LOGO_PATH,
      },
      {
        title: "macOS Intel 64-bit.dmg",
        link: download_prefix + "/osx/Wireshark%20" + versions.development + "%20Intel%2064.dmg",
        icon: APPLE_LOGO_PATH,
      },
      {
        title: "Source Code",
        link: download_prefix + "/src/wireshark-" + versions.development + ".tar.xz",
        icon: CODE_ICON_PATH,
      },
    ],
    documentation: [
      {
        title: "Online (Multiple Pages)",
        link: "/docs/wsug_html_chunked/",
      },
      {
        title: "Online (Single Page)",
        link: "/docs/wsug_html/",
      },
      {
        title: "All Documentation",
        link: "/docs/",
      },
    ],
  };

  return (
    <div className={styles.downloadAccordion}/* onLoad={() => click()}*/>
      <Accordion
        title={"Stable Release: " + versions.stable}
        content={accordionContent.stableRelease}
        variant="bordered"
        open={true}
      />
      <Accordion
        title={"Old Stable Release: " + versions.oldstable}
        content={accordionContent.oldStableRelease}
        variant="bordered"
      />
      {versions.development == null ? "" :
      <Accordion
        title={"Development Release: " + versions.development}
        content={accordionContent.developmentRelease}
        variant="bordered"
      />
      }
      <Accordion
        title="Documentation"
        content={accordionContent.documentation}
        variant="bordered"
      />
    </div>
  );
};

export default DownloadAccordion;
