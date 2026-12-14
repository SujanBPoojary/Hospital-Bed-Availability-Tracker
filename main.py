import java.util.Scanner;

public class Main {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        HospitalManager manager = new HospitalManager();

        int choice;

        do {
            System.out.println("\n===== HOSPITAL BED TRACKER =====");
            System.out.println("1. Add Hospital");
            System.out.println("2. View Hospitals");
            System.out.println("3. Book Bed");
            System.out.println("4. Release Bed");
            System.out.println("5. Exit");

            System.out.print("Enter choice: ");
            choice = sc.nextInt();
            sc.nextLine();

            switch (choice) {

                case 1:
                    System.out.print("Hospital Name: ");
                    String name = sc.nextLine();

                    System.out.print("Total Beds: ");
                    int total = sc.nextInt();

                    System.out.print("Occupied Beds: ");
                    int occupied = sc.nextInt();
                    sc.nextLine();

                    if (total <= 0 || occupied < 0 || occupied > total) {
                        System.out.println("Invalid bed details!");
                        break;
                    }

                    manager.addHospital(
                        new Hospital(name, total, occupied));
                    break;

                case 2:
                    manager.displayHospitals();
                    break;

                case 3:
                    System.out.print("Enter Hospital Name: ");
                    String bookName = sc.nextLine();

                    Hospital h1 = manager.findHospital(bookName);

                    if (h1 != null)
                        h1.bookBed();
                    else
                        System.out.println("Hospital not found!");
                    break;

                case 4:
                    System.out.print("Enter Hospital Name: ");
                    String releaseName = sc.nextLine();

                    Hospital h2 = manager.findHospital(releaseName);

                    if (h2 != null)
                        h2.releaseBed();
                    else
                        System.out.println("Hospital not found!");
                    break;

                case 5:
                    System.out.println("Thank you!");
                    break;

                default:
                    System.out.println("Invalid choice!");
            }

        } while (choice != 5);

        sc.close();
    }
}