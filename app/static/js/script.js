/* ==========================================
   LESSYOUKNOW
   find out how much.
   Global JavaScript
   ========================================== */

"use strict";

document.addEventListener("DOMContentLoaded", () => {

    initializeTheme();
    initializeIcons();
    initializeAnimations();
    initializeButtons();
    initializeForms();

});


/* ==========================================
   1. THEME MANAGEMENT
   ========================================== */

function initializeTheme() {

    const themeButton = document.getElementById("theme-toggle");

    const systemTheme = window.matchMedia(
        "(prefers-color-scheme: dark)"
    );

    let savedTheme = null;

    try {
        savedTheme = localStorage.getItem("lessyouknow-theme") ?? localStorage.getItem("evalora-theme");
    } catch {
        savedTheme = null;
    }

    const useDarkMode =
        savedTheme === "dark" ||
        (savedTheme === null && systemTheme.matches);

    document.body.classList.toggle(
        "dark-mode",
        useDarkMode
    );

    updateThemeIcon();

    if (themeButton) {

        themeButton.addEventListener("click", () => {

            const isDark = document.body.classList.toggle(
                "dark-mode"
            );

            savedTheme = isDark ? "dark" : "light";

            try {
                localStorage.setItem(
                    "lessyouknow-theme",
                    savedTheme
                );
            } catch {
                console.warn("Theme preference could not be saved.");
            }

            updateThemeIcon();

        });
    }

    systemTheme.addEventListener("change", (event) => {

        if (savedTheme === null) {

            document.body.classList.toggle(
                "dark-mode",
                event.matches
            );

            updateThemeIcon();
        }
    });

}


/* ==========================================
   2. THEME ICON MANAGEMENT
   ========================================== */

function updateThemeIcon() {

    const themeButton = document.getElementById(
        "theme-toggle"
    );

    if (!themeButton) {
        return;
    }

    const isDark = document.body.classList.contains(
        "dark-mode"
    );

    const icon = isDark ? "sun" : "moon";

    const label = isDark
        ? "Switch to light mode"
        : "Switch to dark mode";

    themeButton.setAttribute("aria-label", label);

    themeButton.setAttribute("title", label);

    themeButton.setAttribute(
        "aria-pressed",
        String(isDark)
    );

    if (window.lucide) {

        themeButton.innerHTML =
            `<i data-lucide="${icon}"></i>`;

        initializeIcons();

    } else {

        themeButton.textContent = isDark ? "☀" : "☾";

    }
}


/* ==========================================
   3. LUCIDE ICONS
   ========================================== */

function initializeIcons() {

    if (window.lucide) {

        window.lucide.createIcons();

    }
}


/* ==========================================
   4. SCROLL ANIMATIONS
   ========================================== */

function initializeAnimations() {

    const elements = document.querySelectorAll(
        "[data-animate]"
    );

    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    if (
        reducedMotion ||
        !("IntersectionObserver" in window)
    ) {
        return;
    }

    const observer = new IntersectionObserver(

        (entries) => {

            entries.forEach((entry) => {

                if (entry.isIntersecting) {

                    entry.target.classList.add("fade-up");

                    observer.unobserve(entry.target);
                }
            });

        },

        {
            threshold: 0.1
        }

    );

    elements.forEach((element) => {

        observer.observe(element);

    });
}


/* ==========================================
   5. BUTTON INTERACTIONS
   ========================================== */

function initializeButtons() {

    const buttons = document.querySelectorAll(".btn");

    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    if (reducedMotion) {
        return;
    }

    buttons.forEach((button) => {

        button.addEventListener("click", () => {

            if (
                button.disabled ||
                !button.animate
            ) {
                return;
            }

            button.animate(

                [
                    { transform: "scale(1)" },
                    { transform: "scale(0.96)" },
                    { transform: "scale(1)" }
                ],

                {
                    duration: 200,
                    easing: "ease-out"
                }

            );

        });

    });

}


/* ==========================================
   6. FORM SUBMISSION PROTECTION
   ========================================== */

function initializeForms() {

    const forms = document.querySelectorAll(
        'form[method="post" i]'
    );

    forms.forEach((form) => {

        form.addEventListener("submit", (event) => {

            if (event.defaultPrevented) {
                return;
            }

            if (form.dataset.submitting === "true") {

                event.preventDefault();
                return;

            }

            form.dataset.submitting = "true";

            form.setAttribute("aria-busy", "true");

            const buttons = form.querySelectorAll(
                'button[type="submit"], input[type="submit"]'
            );

            buttons.forEach((button) => {

                button.setAttribute(
                    "aria-disabled",
                    "true"
                );

                button.style.opacity = "0.65";
                button.style.cursor = "wait";

            });

            setTimeout(() => {

                resetFormState(form);

            }, 10000);

        });

    });

}


/* ==========================================
   7. RESET FORM STATE
   ========================================== */

function resetFormState(form) {

    delete form.dataset.submitting;

    form.removeAttribute("aria-busy");

    const buttons = form.querySelectorAll(
        'button[type="submit"], input[type="submit"]'
    );

    buttons.forEach((button) => {

        button.removeAttribute("aria-disabled");

        button.style.removeProperty("opacity");

        button.style.removeProperty("cursor");

    });

}


/* ==========================================
   8. RESTORE PAGE AFTER BROWSER BACK
   ========================================== */

window.addEventListener("pageshow", () => {

    document.querySelectorAll(
        'form[data-submitting="true"]'
    ).forEach((form) => {

        resetFormState(form);

    });

});


/* ==========================================
   END OF LESSYOUKNOW GLOBAL JAVASCRIPT
   ========================================== */