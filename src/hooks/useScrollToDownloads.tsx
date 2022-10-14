const useScrollToDownloads = () => {
  const handleDownloadClick = (): void => {
    window.scrollTo({
      top: document.body.scrollHeight,
      left: 0,
      behavior: "smooth",
    });
  };

  return { handleDownloadClick };
};

export default useScrollToDownloads;
