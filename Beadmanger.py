import java.util.ArrayList;

public class BedManager {

    ArrayList<Hospital> list = new ArrayList<>();

    void addHospital(Hospital h) {
        list.add(h);
        System.out.println("Hospital added successfully!");
    }

    void showHospitals() {
        for (Hospital h : list) {
            h.display();
        }
    }

    void bookBed(int id) {
        for (Hospital h : list) {
            if (h.hospitalId == id) {
                if (h.availableBeds > 0) {
                    h.availableBeds--;
                    System.out.println("Bed booked successfully!");
                } else {
                    System.out.println("No beds available!");
                }
                return;
            }
        }
        System.out.println("Hospital not found!");
    }

    void cancelBooking(int id) {
        for (Hospital h : list) {
            if (h.hospitalId == id) {
                if (h.availableBeds < h.totalBeds) {
                    h.availableBeds++;
                    System.out.println("Booking cancelled!");
                } else {
                    System.out.println("No booking to cancel!");
                }
                return;
            }
        }
        System.out.println("Hospital not found!");
    }
}