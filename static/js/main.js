document.addEventListener("DOMContentLoaded", () => {
  // Przykład: focus na formularz po wejściu z kotwicy
  if (window.location.hash === "#rezerwacja") {
    const form = document.querySelector("#rezerwacja");
    if (form) form.scrollIntoView({ behavior: "smooth", block: "start" });
  }
});
document.addEventListener("DOMContentLoaded", () => {
  const calendarEl = document.getElementById("calendar");
  if (calendarEl) {
    const calendar = new FullCalendar.Calendar(calendarEl, {
      initialView: "dayGridMonth",
      locale: "pl",
      headerToolbar: {
        left: "prev,next today",
        center: "title",
        right: "dayGridMonth,timeGridWeek,timeGridDay"
      },
      events: "/api/kalendarz" // Flask endpoint
    });
    calendar.render();
  }
});

