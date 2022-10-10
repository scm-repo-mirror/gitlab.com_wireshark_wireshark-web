import { useState } from "preact/hooks";
import styles from "./Accordion.module.scss";

interface AccordionProps {
  title: string;
  content: { title: string; link: string; icon?: string }[];
}

const Accordion: preact.FunctionComponent<AccordionProps> = ({
  title,
  content,
}) => {
  const [isActive, setIsActive] = useState(false);

  return (
    <div className={styles.accordionItem}>
      <div
        className={styles.accordionTitle}
        onClick={() => setIsActive(!isActive)}
      >
        <div>
          {title} {isActive ? "-" : "+"}
        </div>
      </div>
      {isActive && (
        <div className={styles.accordionContent}>
          <ul>
            {content.map((item) => (
              <li>
                <a href={item.link}>
                  <img src={item.icon} /> {item.title}
                </a>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default Accordion;
