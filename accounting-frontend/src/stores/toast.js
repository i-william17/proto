// stores/toast.js
import { defineStore } from "pinia";
import Toastify from "toastify-js";
import "toastify-js/src/toastify.css";

export const useToastStore = defineStore("toast", {
  actions: {
    show(message, type = "success") {
      Toastify({
        text: message,
        duration: 4000,
        close: true,
        gravity: "top",
        position: "right",
        stopOnFocus: true,
        style: {
          background:
            type === "error"
              ? "linear-gradient(to right, #ef4444, #dc2626)"
              : "linear-gradient(to right, #22c55e, #16a34a)",
          borderRadius: "10px",
          fontWeight: "500",
          color: "#fff",
        },
      }).showToast();
    },

    success(msg) {
      this.show(msg, "success");
    },

    error(msg) {
      this.show(msg, "error");
    },
  },
});
