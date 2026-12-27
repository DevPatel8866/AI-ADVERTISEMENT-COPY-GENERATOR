const SAMPLE_PRESETS = {
    python: {
        product_name: "PyMaster Bootcamp",
        category: "Python Programming Course",
        main_benefit: "Job-Ready Coding Skills",
        target_audience: "B.Tech IT Students",
        problem_solved: "lack of practical coding experience",
        features: "live projects and mentor support",
        keywords: "Python, coding, career",
        offer: "20% Early Bird Discount",
        platform: "Google Ads",
        tone: "Professional",
    },
    fitness: {
        product_name: "FitPulse 30",
        category: "Online Fitness Program",
        main_benefit: "30-Minute Home Workouts",
        target_audience: "Busy Professionals",
        problem_solved: "no time for the gym",
        features: "guided video plans and daily tracking",
        keywords: "fitness, workout, health",
        offer: "7-Day Free Trial",
        platform: "Instagram Ads",
        tone: "Persuasive",
    },
    skincare: {
        product_name: "GlowCare Serum",
        category: "Skincare Products",
        main_benefit: "Hydrated Clear Skin",
        target_audience: "Young Adults",
        problem_solved: "dryness and dullness",
        features: "vitamin C and hyaluronic acid",
        keywords: "skincare, glow, serum",
        offer: "Free Sample on First Order",
        platform: "Facebook Ads",
        tone: "Friendly",
    },
};

function toggleSidebar() {
    const sidebar = document.getElementById("sidebar");
    if (sidebar) sidebar.classList.toggle("open");
}

function showToast(message) {
    const container = document.getElementById("toastContainer");
    if (!container) return;
    const toast = document.createElement("div");
    toast.className = "toast-msg";
    toast.innerHTML = `<i class="fa-solid fa-circle-check text-success me-2"></i>${message}`;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 2500);
}

function copyText(text, toastMessage = "Copied to clipboard!") {
    navigator.clipboard.writeText(text).then(() => {
        showToast(toastMessage);
    }).catch(() => {
        alert("Could not copy text. Please copy manually.");
    });
}

function fillPreset(key) {
    const preset = SAMPLE_PRESETS[key];
    if (!preset) return;
    Object.entries(preset).forEach(([field, value]) => {
        if (field === "platform") {
            const radio = document.querySelector(`input[name="platform"][value="${value}"]`);
            if (radio) radio.checked = true;
        } else {
            const el = document.getElementById(field);
            if (el) el.value = value;
        }
    });
    updateLivePreview();
    showToast("Demo preset loaded!");
}

function showGeneratingState() {
    const btn = document.getElementById("generateBtn");
    if (btn) {
        btn.disabled = true;
        btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Generating Variants...';
    }
}

function updateLivePreview() {
    const container = document.getElementById("livePreviewContainer");
    if (!container) return;

    const selected = document.querySelector('input[name="platform"]:checked');
    const platform = selected ? selected.value : "Google Ads";
    const hLimit = selected ? parseInt(selected.dataset.hlimit, 10) : 30;
    const dLimit = selected ? parseInt(selected.dataset.dlimit, 10) : 90;

    const product = document.getElementById("product_name")?.value.trim() || "Your Product";
    const benefit = document.getElementById("main_benefit")?.value.trim() || "Better Results";
    const audience = document.getElementById("target_audience")?.value.trim() || "your audience";
    const features = document.getElementById("features")?.value.trim() || "smart features";

    const headline = `${product}: ${benefit}`;
    const desc = `${product} helps ${audience} achieve ${benefit} with ${features}.`;

    document.getElementById("previewPlatformBadge").textContent = platform;
    document.getElementById("previewHeadlineCount").textContent = `${Math.min(headline.length, hLimit)} / ${hLimit}`;
    document.getElementById("previewDescCount").textContent = `${Math.min(desc.length, dLimit)} / ${dLimit}`;

    if (platform === "Google Ads") {
        container.innerHTML = `
            <div class="mock-ad-box">
                <small class="text-success fw-semibold">Sponsored &bull; www.example.com</small>
                <h6 class="text-primary fw-bold mt-1 mb-1">${headline.slice(0, hLimit)}</h6>
                <p class="small text-muted mb-0">${desc.slice(0, dLimit)}</p>
            </div>`;
    } else if (platform === "Instagram Ads") {
        container.innerHTML = `
            <div class="mock-ad-box">
                <div class="d-flex align-items-center gap-2 mb-2">
                    <div class="rounded-circle bg-primary text-white d-flex align-items-center justify-content-center" style="width:28px;height:28px;font-size:12px;">${product[0]}</div>
                    <div><strong class="small d-block">${product}</strong><small class="text-muted" style="font-size:11px;">Sponsored</small></div>
                </div>
                <div class="bg-secondary-subtle rounded text-center py-4 mb-2 text-muted small"><i class="fa-regular fa-image fa-2x d-block mb-1"></i>Instagram Visual</div>
                <div class="fw-bold small">${headline.slice(0, hLimit)}</div>
                <p class="small text-muted mb-2">${desc.slice(0, dLimit)}</p>
                <span class="btn btn-sm btn-primary-custom w-100">Learn More</span>
            </div>`;
    } else if (platform === "Facebook Ads" || platform === "LinkedIn Ads") {
        container.innerHTML = `
            <div class="mock-ad-box">
                <div class="d-flex justify-content-between align-items-center mb-2">
                    <strong class="small">${product}</strong>
                    <span class="badge bg-light text-dark border">Sponsored</span>
                </div>
                <p class="small text-dark mb-2">${desc.slice(0, dLimit)}</p>
                <div class="bg-secondary-subtle rounded text-center py-3 mb-2 text-muted small">Campaign Media Placeholder</div>
                <div class="d-flex justify-content-between align-items-center">
                    <strong class="small text-primary">${headline.slice(0, hLimit)}</strong>
                    <span class="badge bg-primary">Get Started</span>
                </div>
            </div>`;
    } else {
        container.innerHTML = `
            <div class="mock-ad-box text-center py-4">
                <span class="badge bg-warning-subtle text-dark mb-2">Display Banner</span>
                <h6 class="fw-bold text-primary">${headline.slice(0, hLimit)}</h6>
                <p class="small text-muted mb-3">${desc.slice(0, dLimit)}</p>
                <span class="btn btn-sm btn-primary-custom">Click Here</span>
            </div>`;
    }
}
