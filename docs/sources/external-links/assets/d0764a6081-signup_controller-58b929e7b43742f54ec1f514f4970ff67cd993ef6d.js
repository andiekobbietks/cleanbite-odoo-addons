import { Controller } from "@hotwired/stimulus";

export default class extends Controller {
  static targets = ["section", "email", "hiddenEmail"];

  next() {
    const currentSection = this.currentSectionIndex();
    if (currentSection < this.sectionTargets.length - 1 && this.validateSection(currentSection)) {
      if (currentSection === 0) {
        this.hiddenEmailTarget.value = this.emailTarget.value;
      }
      this.showSection(currentSection + 1);
    }
  }

  currentSectionIndex() {
    return this.sectionTargets.findIndex((section) => !section.classList.contains("d-none"));
  }

  showSection(index) {
    this.sectionTargets.forEach((section, i) => {
      section.classList.toggle("d-none", i !== index);
    });
  }

  validateSection(currentSection) {
    switch (currentSection) {
      case 0:
        if (!this.emailTarget.checkValidity()) {
          this.emailTarget.reportValidity();
          return false;
        }
        break;
    }
    return true;
  }
};
