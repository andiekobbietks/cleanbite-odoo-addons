import { Controller } from "@hotwired/stimulus";

export default class extends Controller {
    copy(event) {
        event.preventDefault();

        const copyIcon = event.currentTarget
        const credential = copyIcon.getAttribute('data-credential-id')
        const target = document.getElementById(credential)
        const successIcon = copyIcon.nextElementSibling

        navigator.clipboard.writeText(target.value)
            .then(() => {
                successIcon.classList.remove('d-none')
                copyIcon.classList.add('d-none')

                setTimeout(() => {
                    successIcon.classList.add('d-none')
                    copyIcon.classList.remove('d-none')
                }, 1500)
            })
            .catch(err => {
                console.error('Unable to copy text to clipboard', err);
            });
    }
};
