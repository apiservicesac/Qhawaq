// Before the first paint, so the page does not flash light for someone who chose the dark theme.
(function () {
  try {
    if (localStorage.getItem('qhawaq-theme') === 'dark') document.documentElement.classList.add('dark')
  } catch (error) {
    return error
  }
})()
