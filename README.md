# Notes – Απλός Επεξεργαστής Κειμένου (Tkinter)

Περιγραφή:
Η εφαρμογή Notes είναι ένας απλός επεξεργαστής κειμένου γραμμένος σε Python με Tkinter. Επιτρέπει εγγραφή, αποθήκευση και φόρτωση αρχείων .txt και αλλαγή μεγέθους γραμματοσειράς.

Λειτουργίες:

* Save: Αποθήκευση αρχείου, δημιουργία φακέλου αν δεν υπάρχει, ενημέρωση τίτλου, μήνυμα επιτυχίας.
* Load: Φόρτωση αρχείου, αντικατάσταση υπάρχοντος κειμένου, ενημέρωση τίτλου.
* Font: Αύξηση ή μείωση μεγέθους γραμματοσειράς (ελάχιστο μέγεθος 8).
* UI: Toolbar, flat κουμπιά, hover effect, undo support.

Τεχνολογίες:

* Python 3
* Tkinter
* os module

Δομή:

* Συναρτήσεις: savecommand, loadcommand, increase_font, decrease_font, on_enter_button, on_leave_button.
* main(): Δημιουργία παραθύρου, frames, text widget, κουμπιά, event bindings, mainloop.

Εκτέλεση:
python notes.py

Σκοπός:
Εκμάθηση GUI με Tkinter, file I/O, exception handling, event handling, διαχείριση κατάστασης εφαρμογής.
