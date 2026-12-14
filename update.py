// Change the number of available beds for one hospital ward.
// change = -1 when a patient is admitted.
// change = +1 when a patient is discharged.
function updateBeds(id, change) {
    const hospital = hospitals.find(function (h) {
        return h.id === id;
    });

    if (!hospital) {
        return null; // no hospital with this id
    }

    hospital.available += change;

    // Keep the value between 0 and total beds
    if (hospital.available < 0) {
        hospital.available = 0;
    }
    if (hospital.available > hospital.total) {
        hospital.available = hospital.total;
    }

    return hospital;
}
// Called when the Admit / Discharge button is clicked
function handleBedChange(id, change) {
    updateBeds(id, change);
    refreshView(); // redraw the table with the new numbers
}
