import { Controller } from "@hotwired/stimulus";

export default class extends Controller {
  static targets = ["card", "button", "tierInput"];
  static values = { selectedTier: String };

  select(event) {
    const selected = event.currentTarget;

    this.cardTargets.forEach((card) => {
      card.classList.remove("tier-card-highlight");
    });

    selected.classList.add("tier-card-highlight");
    this.selectedTierValue = selected.dataset.tier;
    this.tierInputTarget.value = this.selectedTierValue;
    this.buttonTarget.disabled = false;
  }

  continue(event) {
    if (this.selectedTierValue === "enhanced") {
      event.preventDefault();
      window.location.href = "https://blindsidenetworks.com/contact-2/";
    }
  }
};
