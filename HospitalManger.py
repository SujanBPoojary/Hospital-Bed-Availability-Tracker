import java.util.ArrayList;

public class HospitalManager {

    ArrayList<Hospital> hospitals = new ArrayList<>();

    void addHospital(Hospital h) {
        hospitals.add(h);
        System.out.println("Hospital added successfully!");
    }

    void displayHospitals() {
        if (hospitals.isEmpty()) {
            System.out.println("No hospitals found!");
            return;
        }

        for (Hospital h : hospitals) {
            h.display();
        }
    }

    Hospital findHospital(String name) {
        for (Hospital h : hospitals) {
            if (h.hospitalName.equalsIgnoreCase(name)) {
                return h;
            }
        }
        return null;
    }
}