import { Controller } from "@hotwired/stimulus";

export default class extends Controller {
  change(event){
    let search = document.getElementById('search-bar').value;
    let tab = new URLSearchParams(window.location.search).get('tab') || 'free';
    let url = window.location.pathname + "?page=1&tab=" + tab + "&search=" + encodeURIComponent(search);
    window.location.replace(url);
  }
};
