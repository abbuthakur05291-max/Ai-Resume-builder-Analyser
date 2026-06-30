(function () {
    function refreshIcons() {
        if (window.lucide) {
            window.lucide.createIcons();
        }
    }

    refreshIcons();

    document.querySelectorAll("form[data-confirm]").forEach(function (form) {
        form.addEventListener("submit", function (event) {
            var message = form.getAttribute("data-confirm") || "Are you sure?";
            if (!window.confirm(message)) {
                event.preventDefault();
            }
        });
    });

    var form = document.querySelector("[data-resume-form]");
    var preview = document.getElementById("livePreview");

    if (!form || !preview) {
        return;
    }

    var fields = [
        "full_name",
        "email",
        "phone",
        "address",
        "career_objective",
        "skills",
        "education",
        "experience",
        "projects",
        "certifications",
        "languages",
        "achievements",
        "template"
    ];

    function escapeHtml(value) {
        return String(value || "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    }

    function getField(name) {
        var element = form.elements[name];
        if (!element) {
            return "";
        }
        return element.value || "";
    }

    function splitItems(value) {
        return String(value || "")
            .split(/[\n,;|]+/)
            .map(function (item) {
                return item.trim().replace(/^-+/, "").trim();
            })
            .filter(Boolean);
    }

    function paragraph(value) {
        return escapeHtml(value).replace(/\n/g, "<br>");
    }

    function section(title, value, mode) {
        if (!String(value || "").trim()) {
            return "";
        }

        if (mode === "chips") {
            var chips = splitItems(value).map(function (item) {
                return "<span>" + escapeHtml(item) + "</span>";
            }).join("");
            return "<section class=\"resume-section\"><h2>" + title + "</h2><div class=\"skill-list\">" + chips + "</div></section>";
        }

        if (mode === "list") {
            var items = splitItems(value).map(function (item) {
                return "<li>" + escapeHtml(item) + "</li>";
            }).join("");
            return "<section class=\"resume-section\"><h2>" + title + "</h2><ul>" + items + "</ul></section>";
        }

        return "<section class=\"resume-section\"><h2>" + title + "</h2><p>" + paragraph(value) + "</p></section>";
    }

    function renderPreview() {
        var data = {};
        fields.forEach(function (field) {
            data[field] = getField(field);
        });

        var templateName = data.template || "professional";
        var contact = [data.email, data.phone, data.address]
            .filter(function (value) { return String(value || "").trim(); })
            .map(function (value) { return "<span>" + escapeHtml(value) + "</span>"; })
            .join("");

        preview.innerHTML =
            "<article class=\"resume-paper template-" + escapeHtml(templateName) + "\">" +
                "<header class=\"resume-header\">" +
                    "<h1>" + escapeHtml(data.full_name || "Your Name") + "</h1>" +
                    "<div class=\"resume-contact\">" + contact + "</div>" +
                "</header>" +
                section("Career Objective", data.career_objective) +
                section("Skills", data.skills, "chips") +
                section("Education", data.education) +
                section("Experience", data.experience) +
                section("Projects", data.projects) +
                section("Certifications", data.certifications, "list") +
                section("Languages", data.languages, "list") +
                section("Achievements", data.achievements) +
            "</article>";
    }

    form.addEventListener("input", renderPreview);
    form.addEventListener("change", renderPreview);
    renderPreview();
})();
