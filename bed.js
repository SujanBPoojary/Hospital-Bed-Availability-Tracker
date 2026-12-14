// Decide the status label from the number of free beds
function getStatus(hospital) {
  if (hospital.available === 0) return "Full";
  if (hospital.available <= 5) return "Limited";
  return "Available";
}
// Draw the table rows for the given list of hospitals
function renderBeds(list) {
  const tbody = document.getElementById("bed-table-body");
  tbody.innerHTML = "";
  if (list.length === 0) {
    tbody.innerHTML = '<tr><td colspan="7">No hospitals found</td></tr>';
    return;
  }
  list.forEach(function (h) {
    const status = getStatus(h);
    const row = document.createElement("tr");
    row.innerHTML =
      "<td>" + h.name + "</td>" +
      "<td>" + h.area + "</td>" +
      "<td>" + h.ward + "</td>" +
      "<td>" + h.total + "</td>" +
      "<td>" + h.available + "</td>" +
      '<td><span class="badge ' + status.toLowerCase() + '">' +
        status + "</span></td>" +
      "<td>" +
Page 6
Hospital Bed Availability Tracker - Git Project Guide
        '<button onclick="handleBedChange(' + h.id + ', -1)">Admit</button> ' +
        '<button onclick="handleBedChange(' + h.id + ', 1)">Discharge</button>' +
      "</td>";
    tbody.appendChild(row);
  });
}