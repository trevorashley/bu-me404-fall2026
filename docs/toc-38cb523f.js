// Populate the sidebar
//
// This is a script, and not included directly in the page, to control the total size of the book.
// The TOC contains an entry for each page, so if each page includes a copy of the TOC,
// the total size of the page becomes O(n**2).
class MDBookSidebarScrollbox extends HTMLElement {
    constructor() {
        super();
    }
    connectedCallback() {
        this.innerHTML = '<ol class="chapter"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/overview.html">Overview</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/syllabus.html">Syllabus</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/schedule.html">Schedule</a></span></li><li class="chapter-item expanded "><li class="spacer"></li></li><li class="chapter-item expanded "><li class="part-title">Assignments</li></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments.html"><strong aria-hidden="true">1.</strong> Assignments</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps1/ps1.html"><strong aria-hidden="true">1.1.</strong> Problem Set 1</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps1/ps1-answers.html"><strong aria-hidden="true">1.1.1.</strong> Solutions</a></span></li></ol><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps2/ps2.html"><strong aria-hidden="true">1.2.</strong> Problem Set 2</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps2/ps2-answers.html"><strong aria-hidden="true">1.2.1.</strong> Solutions</a></span></li></ol><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps3/ps3.html"><strong aria-hidden="true">1.3.</strong> Problem Set 3</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps3/ps3-answers.html"><strong aria-hidden="true">1.3.1.</strong> Solutions</a></span></li></ol><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps4/ps4.html"><strong aria-hidden="true">1.4.</strong> Problem Set 4 (Midterm Study Guide)</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps4/ps4-answers.html"><strong aria-hidden="true">1.4.1.</strong> Solutions</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps4/formula-sheet.html"><strong aria-hidden="true">1.4.2.</strong> Midterm Formula Sheet</a></span></li></ol><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps5/ps5.html"><strong aria-hidden="true">1.5.</strong> Problem Set 5</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps5/ps5-answers.html"><strong aria-hidden="true">1.5.1.</strong> Solutions</a></span></li></ol><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/midterm-reattempt/midterm-reattempt.html"><strong aria-hidden="true">1.6.</strong> Midterm Exam Reattempt</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ps6/ps6.html"><strong aria-hidden="true">1.7.</strong> Problem Set 6</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/ec/ec.html"><strong aria-hidden="true">1.8.</strong> Extra Credit</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/final-study-guide/final-study-guide.html"><strong aria-hidden="true">1.9.</strong> Final Exam Study Guide</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/final-study-guide/formula-sheet.html"><strong aria-hidden="true">1.9.1.</strong> Final Formula Sheet</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/assignments/final-study-guide/final-study-guide-answers.html"><strong aria-hidden="true">1.9.2.</strong> Solutions</a></span></li></ol></li></ol><li class="chapter-item expanded "><li class="spacer"></li></li><li class="chapter-item expanded "><li class="part-title">Class Activities</li></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-activities.html"><strong aria-hidden="true">2.</strong> Class Activities</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-activities/root-locus-five-rules.html"><strong aria-hidden="true">2.1.</strong> Root Locus, One Rule at a Time</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-activities/root-locus-five-rules-answers.html"><strong aria-hidden="true">2.1.1.</strong> Answers</a></span></li></ol><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-activities/root-locus-gain-design.html"><strong aria-hidden="true">2.2.</strong> Root locus: read, predict, and check</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-activities/root-locus-gain-design-answers.html"><strong aria-hidden="true">2.2.1.</strong> Answers</a></span></li></ol></li></ol><li class="chapter-item expanded "><li class="spacer"></li></li><li class="chapter-item expanded "><li class="part-title">Book and Class Notes</li></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes.html"><strong aria-hidden="true">3.</strong> Book Notes</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/introduction_student.html"><strong aria-hidden="true">3.1.</strong> Introduction to Control</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/modeling-and-dynamics-poles_student.html"><strong aria-hidden="true">3.2.</strong> Modeling and Dynamics: Poles</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/modeling-and-dynamics-zeroes_student.html"><strong aria-hidden="true">3.3.</strong> Modeling and Dynamics: Zeros</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/signals-fourier_student.html"><strong aria-hidden="true">3.4.</strong> Signals (Fourier)</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/convolution-impulse-response_student.html"><strong aria-hidden="true">3.5.</strong> Convolution &amp; Impulse Response</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/block-diagrams_student.html"><strong aria-hidden="true">3.6.</strong> Block Diagrams</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/time-domain-specs_student.html"><strong aria-hidden="true">3.7.</strong> Time-Domain Specifications</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/stability_student.html"><strong aria-hidden="true">3.8.</strong> Stability</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/feedback-properties_student.html"><strong aria-hidden="true">3.9.</strong> Feedback Properties</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/pid-control_student.html"><strong aria-hidden="true">3.10.</strong> PID Control</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/system-type_student.html"><strong aria-hidden="true">3.11.</strong> System Type</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/pid-tuning_student.html"><strong aria-hidden="true">3.12.</strong> PID Tuning and Implementation</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/root-locus-construction_student.html"><strong aria-hidden="true">3.13.</strong> Root Locus I: Construction</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/root-locus-gain-design_student.html"><strong aria-hidden="true">3.14.</strong> Root Locus II: Illustrative Loci and Gain Selection</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/root-locus-lead-pd_student.html"><strong aria-hidden="true">3.15.</strong> Root Locus III: PD and Lead</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/root-locus-lag-pi_student.html"><strong aria-hidden="true">3.16.</strong> Root Locus IV: Lag, PI, and Extensions</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/frequency-response_student.html"><strong aria-hidden="true">3.17.</strong> Frequency Response I</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/frequency-response-bode_student.html"><strong aria-hidden="true">3.18.</strong> Frequency Response II: Bode Plots</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/frequency-response-steady-state-errors_student.html"><strong aria-hidden="true">3.19.</strong> Frequency Response III: Steady-State Errors</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/frequency-response-neutral-stability_student.html"><strong aria-hidden="true">3.20.</strong> Frequency Response IV: Neutral Stability</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/frequency-response-nyquist_student.html"><strong aria-hidden="true">3.21.</strong> Frequency Response V: Nyquist Plots</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/frequency-response-stability-margins_student.html"><strong aria-hidden="true">3.22.</strong> Frequency Response VI: Stability Margins</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><span><strong aria-hidden="true">3.23.</strong> Frequency Response VII: Gain &amp; Phase</span></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><span><strong aria-hidden="true">3.24.</strong> Frequency Response VIII: Closed-Loop</span></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><span><strong aria-hidden="true">3.25.</strong> Frequency Response IX: PD &amp; Lead Compensation</span></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><span><strong aria-hidden="true">3.26.</strong> Frequency Response X: PI &amp; Lag Compensation</span></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><span><strong aria-hidden="true">3.27.</strong> Frequency Response XI: PID Design</span></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/book-notes/control-in-the-real-world_student.html"><strong aria-hidden="true">3.28.</strong> Control in the Real World: What Comes Next</a></span></li></ol><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes.html"><strong aria-hidden="true">4.</strong> Class Notes</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20260910.html"><strong aria-hidden="true">4.1.</strong> 09/10/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20260915.html"><strong aria-hidden="true">4.2.</strong> 09/15/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20260917.html"><strong aria-hidden="true">4.3.</strong> 09/17/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20260922.html"><strong aria-hidden="true">4.4.</strong> 09/22/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20260924.html"><strong aria-hidden="true">4.5.</strong> 09/24/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20260929.html"><strong aria-hidden="true">4.6.</strong> 09/29/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261001.html"><strong aria-hidden="true">4.7.</strong> 10/01/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261006.html"><strong aria-hidden="true">4.8.</strong> 10/06/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261008.html"><strong aria-hidden="true">4.9.</strong> 10/08/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261015.html"><strong aria-hidden="true">4.10.</strong> 10/15/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261020.html"><strong aria-hidden="true">4.11.</strong> 10/20/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261022.html"><strong aria-hidden="true">4.12.</strong> 10/22/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261027.html"><strong aria-hidden="true">4.13.</strong> 10/27/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261029.html"><strong aria-hidden="true">4.14.</strong> 10/29/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261103.html"><strong aria-hidden="true">4.15.</strong> 11/03/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261105.html"><strong aria-hidden="true">4.16.</strong> 11/05/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261110.html"><strong aria-hidden="true">4.17.</strong> 11/10/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261112.html"><strong aria-hidden="true">4.18.</strong> 11/12/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261117.html"><strong aria-hidden="true">4.19.</strong> 11/17/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261119.html"><strong aria-hidden="true">4.20.</strong> 11/19/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261124.html"><strong aria-hidden="true">4.21.</strong> 11/24/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261126.html"><strong aria-hidden="true">4.22.</strong> 11/26/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261201.html"><strong aria-hidden="true">4.23.</strong> 12/1/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261203.html"><strong aria-hidden="true">4.24.</strong> 12/3/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261208.html"><strong aria-hidden="true">4.25.</strong> 12/8/2026</a></span></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/class-notes/20261210.html"><strong aria-hidden="true">4.26.</strong> 12/10/2026</a></span></li></ol><li class="chapter-item expanded "><li class="spacer"></li></li><li class="chapter-item expanded "><li class="part-title">Frequently Asked Questions</li></li><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/faqs.html"><strong aria-hidden="true">5.</strong> FAQs</a></span><ol class="section"><li class="chapter-item expanded "><span class="chapter-link-wrapper"><a href="content/faqs/ode_background.html"><strong aria-hidden="true">5.1.</strong> ODE Review</a></span></li></ol></li></ol>';
        // Set the current, active page, and reveal it if it's hidden
        let current_page = document.location.href.toString().split('#')[0].split('?')[0];
        if (current_page.endsWith('/')) {
            current_page += 'index.html';
        }
        const links = Array.prototype.slice.call(this.querySelectorAll('a'));
        const l = links.length;
        // Whether or not a chapter (like `README.md`) generates the index page itself.
        // If it does, then the first chapter must not be treated as the index alias.
        const has_index_chapter = links.some(link => link.getAttribute('href') === 'index.html');
        for (let i = 0; i < l; ++i) {
            const link = links[i];
            const href = link.getAttribute('href');
            if (href && !href.startsWith('#') && !/^(?:[a-z+]+:)?\/\//.test(href)) {
                link.href = path_to_root + href;
            }
            // The 'index' page is supposed to alias the first chapter in the book.
            // Check both with and without the '.html' suffix to be robust against pretty URLs
            if (link.href.replace(/\.html$/, '') === current_page.replace(/\.html$/, '')
                || i === 0
                && !has_index_chapter
                && path_to_root === ''
                && current_page.endsWith('/index.html')) {
                link.classList.add('active');
                let parent = link.parentElement;
                while (parent) {
                    if (parent.tagName === 'LI' && parent.classList.contains('chapter-item')) {
                        parent.classList.add('expanded');
                    }
                    parent = parent.parentElement;
                }
            }
        }
        // Track and set sidebar scroll position
        this.addEventListener('click', e => {
            if (e.target.tagName === 'A') {
                const clientRect = e.target.getBoundingClientRect();
                const sidebarRect = this.getBoundingClientRect();
                sessionStorage.setItem('sidebar-scroll-offset', clientRect.top - sidebarRect.top);
            }
        }, { passive: true });
        const sidebarScrollOffset = sessionStorage.getItem('sidebar-scroll-offset');
        sessionStorage.removeItem('sidebar-scroll-offset');
        if (sidebarScrollOffset !== null) {
            // preserve sidebar scroll position when navigating via links within sidebar
            const activeSection = this.querySelector('.active');
            if (activeSection) {
                const clientRect = activeSection.getBoundingClientRect();
                const sidebarRect = this.getBoundingClientRect();
                const currentOffset = clientRect.top - sidebarRect.top;
                this.scrollTop += currentOffset - parseFloat(sidebarScrollOffset);
            }
        } else {
            // scroll sidebar to current active section when navigating via
            // 'next/previous chapter' buttons
            const activeSection = document.querySelector('#mdbook-sidebar .active');
            if (activeSection) {
                activeSection.scrollIntoView({ block: 'center' });
            }
        }
        // Toggle buttons
        const sidebarAnchorToggles = document.querySelectorAll('.chapter-fold-toggle');
        function toggleSection(ev) {
            ev.currentTarget.parentElement.parentElement.classList.toggle('expanded');
        }
        Array.from(sidebarAnchorToggles).forEach(el => {
            el.addEventListener('click', toggleSection);
        });
    }
}
window.customElements.define('mdbook-sidebar-scrollbox', MDBookSidebarScrollbox);


// ---------------------------------------------------------------------------
// Support for dynamically adding headers to the sidebar.

(function() {
    // This is used to detect which direction the page has scrolled since the
    // last scroll event.
    let lastKnownScrollPosition = 0;
    // This is the threshold in px from the top of the screen where it will
    // consider a header the "current" header when scrolling down.
    const defaultDownThreshold = 150;
    // Same as defaultDownThreshold, except when scrolling up.
    const defaultUpThreshold = 300;
    // The threshold is a virtual horizontal line on the screen where it
    // considers the "current" header to be above the line. The threshold is
    // modified dynamically to handle headers that are near the bottom of the
    // screen, and to slightly offset the behavior when scrolling up vs down.
    let threshold = defaultDownThreshold;
    // This is used to disable updates while scrolling. This is needed when
    // clicking the header in the sidebar, which triggers a scroll event. It
    // is somewhat finicky to detect when the scroll has finished, so this
    // uses a relatively dumb system of disabling scroll updates for a short
    // time after the click.
    let disableScroll = false;
    // Array of header elements on the page.
    let headers;
    // Array of li elements that are initially collapsed headers in the sidebar.
    // I'm not sure why eslint seems to have a false positive here.
    // eslint-disable-next-line prefer-const
    let headerToggles = [];
    // This is a debugging tool for the threshold which you can enable in the console.
    let thresholdDebug = false;

    // Updates the threshold based on the scroll position.
    function updateThreshold() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        const windowHeight = window.innerHeight;
        const documentHeight = document.documentElement.scrollHeight;

        // The number of pixels below the viewport, at most documentHeight.
        // This is used to push the threshold down to the bottom of the page
        // as the user scrolls towards the bottom.
        const pixelsBelow = Math.max(0, documentHeight - (scrollTop + windowHeight));
        // The number of pixels above the viewport, at least defaultDownThreshold.
        // Similar to pixelsBelow, this is used to push the threshold back towards
        // the top when reaching the top of the page.
        const pixelsAbove = Math.max(0, defaultDownThreshold - scrollTop);
        // How much the threshold should be offset once it gets close to the
        // bottom of the page.
        const bottomAdd = Math.max(0, windowHeight - pixelsBelow - defaultDownThreshold);
        let adjustedBottomAdd = bottomAdd;

        // Adjusts bottomAdd for a small document. The calculation above
        // assumes the document is at least twice the windowheight in size. If
        // it is less than that, then bottomAdd needs to be shrunk
        // proportional to the difference in size.
        if (documentHeight < windowHeight * 2) {
            const maxPixelsBelow = documentHeight - windowHeight;
            const t = 1 - pixelsBelow / Math.max(1, maxPixelsBelow);
            const clamp = Math.max(0, Math.min(1, t));
            adjustedBottomAdd *= clamp;
        }

        let scrollingDown = true;
        if (scrollTop < lastKnownScrollPosition) {
            scrollingDown = false;
        }

        if (scrollingDown) {
            // When scrolling down, move the threshold up towards the default
            // downwards threshold position. If near the bottom of the page,
            // adjustedBottomAdd will offset the threshold towards the bottom
            // of the page.
            const amountScrolledDown = scrollTop - lastKnownScrollPosition;
            const adjustedDefault = defaultDownThreshold + adjustedBottomAdd;
            threshold = Math.max(adjustedDefault, threshold - amountScrolledDown);
        } else {
            // When scrolling up, move the threshold down towards the default
            // upwards threshold position. If near the bottom of the page,
            // quickly transition the threshold back up where it normally
            // belongs.
            const amountScrolledUp = lastKnownScrollPosition - scrollTop;
            const adjustedDefault = defaultUpThreshold - pixelsAbove
                + Math.max(0, adjustedBottomAdd - defaultDownThreshold);
            threshold = Math.min(adjustedDefault, threshold + amountScrolledUp);
        }

        if (documentHeight <= windowHeight) {
            threshold = 0;
        }

        if (thresholdDebug) {
            const id = 'mdbook-threshold-debug-data';
            let data = document.getElementById(id);
            if (data === null) {
                data = document.createElement('div');
                data.id = id;
                data.style.cssText = `
                    position: fixed;
                    top: 50px;
                    right: 10px;
                    background-color: 0xeeeeee;
                    z-index: 9999;
                    pointer-events: none;
                `;
                document.body.appendChild(data);
            }
            data.innerHTML = `
                <table>
                  <tr><td>documentHeight</td><td>${documentHeight.toFixed(1)}</td></tr>
                  <tr><td>windowHeight</td><td>${windowHeight.toFixed(1)}</td></tr>
                  <tr><td>scrollTop</td><td>${scrollTop.toFixed(1)}</td></tr>
                  <tr><td>pixelsAbove</td><td>${pixelsAbove.toFixed(1)}</td></tr>
                  <tr><td>pixelsBelow</td><td>${pixelsBelow.toFixed(1)}</td></tr>
                  <tr><td>bottomAdd</td><td>${bottomAdd.toFixed(1)}</td></tr>
                  <tr><td>adjustedBottomAdd</td><td>${adjustedBottomAdd.toFixed(1)}</td></tr>
                  <tr><td>scrollingDown</td><td>${scrollingDown}</td></tr>
                  <tr><td>threshold</td><td>${threshold.toFixed(1)}</td></tr>
                </table>
            `;
            drawDebugLine();
        }

        lastKnownScrollPosition = scrollTop;
    }

    function drawDebugLine() {
        if (!document.body) {
            return;
        }
        const id = 'mdbook-threshold-debug-line';
        const existingLine = document.getElementById(id);
        if (existingLine) {
            existingLine.remove();
        }
        const line = document.createElement('div');
        line.id = id;
        line.style.cssText = `
            position: fixed;
            top: ${threshold}px;
            left: 0;
            width: 100vw;
            height: 2px;
            background-color: red;
            z-index: 9999;
            pointer-events: none;
        `;
        document.body.appendChild(line);
    }

    function mdbookEnableThresholdDebug() {
        thresholdDebug = true;
        updateThreshold();
        drawDebugLine();
    }

    window.mdbookEnableThresholdDebug = mdbookEnableThresholdDebug;

    // Updates which headers in the sidebar should be expanded. If the current
    // header is inside a collapsed group, then it, and all its parents should
    // be expanded.
    function updateHeaderExpanded(currentA) {
        // Add expanded to all header-item li ancestors.
        let current = currentA.parentElement;
        while (current) {
            if (current.tagName === 'LI' && current.classList.contains('header-item')) {
                current.classList.add('expanded');
            }
            current = current.parentElement;
        }
    }

    // Updates which header is marked as the "current" header in the sidebar.
    // This is done with a virtual Y threshold, where headers at or below
    // that line will be considered the current one.
    function updateCurrentHeader() {
        if (!headers || !headers.length) {
            return;
        }

        // Reset the classes, which will be rebuilt below.
        const els = document.getElementsByClassName('current-header');
        for (const el of els) {
            el.classList.remove('current-header');
        }
        for (const toggle of headerToggles) {
            toggle.classList.remove('expanded');
        }

        // Find the last header that is above the threshold.
        let lastHeader = null;
        for (const header of headers) {
            const rect = header.getBoundingClientRect();
            if (rect.top <= threshold) {
                lastHeader = header;
            } else {
                break;
            }
        }
        if (lastHeader === null) {
            lastHeader = headers[0];
            const rect = lastHeader.getBoundingClientRect();
            const windowHeight = window.innerHeight;
            if (rect.top >= windowHeight) {
                return;
            }
        }

        // Get the anchor in the summary.
        const href = '#' + lastHeader.id;
        const a = [...document.querySelectorAll('.header-in-summary')]
            .find(element => element.getAttribute('href') === href);
        if (!a) {
            return;
        }

        a.classList.add('current-header');

        updateHeaderExpanded(a);
    }

    // Updates which header is "current" based on the threshold line.
    function reloadCurrentHeader() {
        if (disableScroll) {
            return;
        }
        updateThreshold();
        updateCurrentHeader();
    }


    // When clicking on a header in the sidebar, this adjusts the threshold so
    // that it is located next to the header. This is so that header becomes
    // "current".
    function headerThresholdClick(event) {
        // See disableScroll description why this is done.
        disableScroll = true;
        setTimeout(() => {
            disableScroll = false;
        }, 100);
        // requestAnimationFrame is used to delay the update of the "current"
        // header until after the scroll is done, and the header is in the new
        // position.
        requestAnimationFrame(() => {
            requestAnimationFrame(() => {
                // Closest is needed because if it has child elements like <code>.
                const a = event.target.closest('a');
                const href = a.getAttribute('href');
                const targetId = href.substring(1);
                const targetElement = document.getElementById(targetId);
                if (targetElement) {
                    threshold = targetElement.getBoundingClientRect().bottom;
                    updateCurrentHeader();
                }
            });
        });
    }

    // Takes the nodes from the given head and copies them over to the
    // destination, along with some filtering.
    function filterHeader(source, dest) {
        const clone = source.cloneNode(true);
        clone.querySelectorAll('mark').forEach(mark => {
            mark.replaceWith(...mark.childNodes);
        });
        dest.append(...clone.childNodes);
    }

    // Scans page for headers and adds them to the sidebar.
    document.addEventListener('DOMContentLoaded', function() {
        const activeSection = document.querySelector('#mdbook-sidebar .active');
        if (activeSection === null) {
            return;
        }

        const main = document.getElementsByTagName('main')[0];
        headers = Array.from(main.querySelectorAll('h2, h3, h4, h5, h6'))
            .filter(h => h.id !== '' && h.children.length && h.children[0].tagName === 'A');

        if (headers.length === 0) {
            return;
        }

        // Build a tree of headers in the sidebar.

        const stack = [];

        const firstLevel = parseInt(headers[0].tagName.charAt(1));
        for (let i = 1; i < firstLevel; i++) {
            const ol = document.createElement('ol');
            ol.classList.add('section');
            if (stack.length > 0) {
                stack[stack.length - 1].ol.appendChild(ol);
            }
            stack.push({level: i + 1, ol: ol});
        }

        // The level where it will start folding deeply nested headers.
        const foldLevel = 3;

        for (let i = 0; i < headers.length; i++) {
            const header = headers[i];
            const level = parseInt(header.tagName.charAt(1));

            const currentLevel = stack[stack.length - 1].level;
            if (level > currentLevel) {
                // Begin nesting to this level.
                for (let nextLevel = currentLevel + 1; nextLevel <= level; nextLevel++) {
                    const ol = document.createElement('ol');
                    ol.classList.add('section');
                    const last = stack[stack.length - 1];
                    const lastChild = last.ol.lastChild;
                    // Handle the case where jumping more than one nesting
                    // level, which doesn't have a list item to place this new
                    // list inside of.
                    if (lastChild) {
                        lastChild.appendChild(ol);
                    } else {
                        last.ol.appendChild(ol);
                    }
                    stack.push({level: nextLevel, ol: ol});
                }
            } else if (level < currentLevel) {
                while (stack.length > 1 && stack[stack.length - 1].level > level) {
                    stack.pop();
                }
            }

            const li = document.createElement('li');
            li.classList.add('header-item');
            li.classList.add('expanded');
            if (level < foldLevel) {
                li.classList.add('expanded');
            }
            const span = document.createElement('span');
            span.classList.add('chapter-link-wrapper');
            const a = document.createElement('a');
            span.appendChild(a);
            a.href = '#' + header.id;
            a.classList.add('header-in-summary');
            filterHeader(header.children[0], a);
            a.addEventListener('click', headerThresholdClick);
            const nextHeader = headers[i + 1];
            if (nextHeader !== undefined) {
                const nextLevel = parseInt(nextHeader.tagName.charAt(1));
                if (nextLevel > level && level >= foldLevel) {
                    const toggle = document.createElement('a');
                    toggle.classList.add('chapter-fold-toggle');
                    toggle.classList.add('header-toggle');
                    toggle.addEventListener('click', () => {
                        li.classList.toggle('expanded');
                    });
                    const toggleDiv = document.createElement('div');
                    toggleDiv.textContent = '❱';
                    toggle.appendChild(toggleDiv);
                    span.appendChild(toggle);
                    headerToggles.push(li);
                }
            }
            li.appendChild(span);

            const currentParent = stack[stack.length - 1];
            currentParent.ol.appendChild(li);
        }

        const onThisPage = document.createElement('div');
        onThisPage.classList.add('on-this-page');
        onThisPage.append(stack[0].ol);
        const activeItemSpan = activeSection.parentElement;
        activeItemSpan.after(onThisPage);
    });

    document.addEventListener('DOMContentLoaded', reloadCurrentHeader);
    document.addEventListener('scroll', reloadCurrentHeader, { passive: true });
})();

