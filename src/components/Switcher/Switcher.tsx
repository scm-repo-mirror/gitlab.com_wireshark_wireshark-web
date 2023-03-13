import { useEffect, useState } from "preact/hooks";
import styles from "./Switcher.module.scss"
import { THEME_OPTIONS } from "../../utils/types";

const Switcher = () => {
  const [isLightMode, setIsLightMode] = useState(localStorage.getItem("theme") === THEME_OPTIONS.LIGHT);

  useEffect(() => {
    if (isLightMode) {
      localStorage.setItem("theme", THEME_OPTIONS.LIGHT);
      document.documentElement.className = THEME_OPTIONS.LIGHT
    } else {
      localStorage.setItem("theme", THEME_OPTIONS.DARK)
      document.documentElement.className = THEME_OPTIONS.DARK
    }
  }, [isLightMode])

  return (
    <div className={styles.switchWrapper}>
      {isLightMode && <img onClick={() => setIsLightMode(false)} className={styles.sun} src="/assets/icons/phosphor/sun.svg" />}
      {!isLightMode && <img onClick={() => setIsLightMode(true)} className={styles.moon} src="/assets/icons/phosphor/moon.svg" />}
    </div>
  )
}

export default Switcher;
