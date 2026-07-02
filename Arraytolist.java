import java.util.*;

public class Arraytolist 
{
    public static void main(String[] args) 
    {
        String[] array = {"apple", "banana", "cherry", "date"};

        // Convert array to list
        List<String> list = Arrays.asList(array);

        // Print the list
        System.out.println("List: " + list);
    }
}
