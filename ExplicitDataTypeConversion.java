public class ExplicitDataTypeConversion {
        public static void main(String[] args) {
                double a = 50.50;
                System.out.println("double representation" + a);

                float f = (float) a;
                System.out.println("float representation" + f);

                long b = (long) a;
                System.out.println("long representation" + b);

                int c = (int) b;
                System.out.println("int representation" + c);
        }
}
//output:
// java ExplicitDataTypeConversion.java
// double representation50.5
// float representation50.5
// long representation50
// int representation50

