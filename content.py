# Define content for each topic
content = {
    "Types of Data Structures": {
        "video": "https://www.youtube.com/watch?v=HJDrrZduDc8",  # Replace with your actual video
        "codes": {
            "C": """
No Code
""",
            "C++": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Complexity Analysis": {
        "video": "https://www.youtube.com/watch?v=ZyTLvK6Y1I0",  # Replace with your own
        "codes": {
            "C": """
No Code
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Time Complexity Analysis": {
        "video": "https://www.youtube.com/watch?v=wjxmsFcWuMM",  # Replace with your own
        "codes": {
            "C": """
No Code
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

        "Comparison of Various Time Complexities": {
        "video": "https://www.youtube.com/watch?v=Sq0YwHnX3SM",  # Replace with your own
        "codes": {
            "C": """
No Code
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Linear Search Theory and Pseudocode": {
        "video": "https://www.youtube.com/watch?v=-6ZXyV2SlbY",  # Replace with your own
        "codes": {
            "C": """
No Code
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Find a value in an array - Linear Search": {
        "video": "https://www.youtube.com/watch?v=RHOWuwrwT4U",  # Replace with your own
        "codes": {
            "C": """
#include <stdio.h>

int search(int arr[], int target, int len)
{
    for(int i = 0; i<len; i++){
        if(arr[i] == target) return i;
    }
    return -1;
}

int main()
{
    int arr[] = {3,2,4,9,5};
    int target = 10;
    int len = sizeof(arr)/sizeof(int);

    int res = search(arr, target, len);
    printf("Result: %d\\n", res);
    return 0;
}
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Find the max and min value from an array - Linear Search": {
        "video": "https://www.youtube.com/watch?v=PORIPPukrCw",  # Replace with your own
        "codes": {
            "C": """
#include <stdio.h>

void findMax(int arr[], int len){
    int max = arr[0];
    for(int i = 1;i<len;i++){
        if(arr[i] > max) max = arr[i];
    }
    printf("%d\\n", max);
}


void findMin(int arr[], int len){
    int min = arr[0];
    for(int i = 1;i<len;i++){
        if(arr[i] < min) min = arr[i];
    }
    printf("%d\\n", min);
}
int main()
{
    int arr[] = {6,4,3,8,1};
    int len = sizeof(arr)/ sizeof(int);

    findMin(arr, len);
    return 0;
}
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Count the  frequency of a number": {
        "video": "https://www.youtube.com/watch?v=gqSGJmgYxE8",  # Replace with your own
        "codes": {
            "C": """
#include <stdio.h>
int countFrequency(int arr[], int len, int target){
    int count = 0;
    for(int i = 0;i<len;i++){
        if(arr[i] == target) count++;
    }
    return count;
}
int main()
{
    int arr[] = {4,3,2,3,2,4,2,6};
    int len = sizeof(arr)/ sizeof(int);
    int target;
    scanf("%d", &target);
    int result = countFrequency(arr, len, target);
    printf("%d\\n",result);


    return 0;
}
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

     "Find the second max of an array": {
        "video": "https://www.youtube.com/watch?v=fTqiojnndZs",  # Replace with your own
        "codes": {
            "C": """
#include <stdio.h>

int main()
{
    int arr[] = {4,4,4,4};
    int len = sizeof(arr)/ sizeof(int);

    int max = arr[0];
    int smax = arr[0];

    for(int i = 0;i<len;i++){
        if(arr[i] > max){
            smax = max;
            max = arr[i];
        }
        if(arr[i] < max && arr[i] > smax ) smax = arr[i];
    }

    if(max == smax) printf("No second max value\\n");
    else printf("Second max: %d\\n", smax);

    return 0;
}
""",
            "CPP": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Intro to Binary Search: theory and Example": {
        "video": "https://www.youtube.com/watch?v=qJQJ1OrKgoY",  # Replace with your actual video
        "codes": {
            "C": """
No Code
""",
            "C++": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    "Binary Search Implementation": {
        "video": "https://www.youtube.com/watch?v=R27neXP7Ro0",  # Replace with your actual video
        "codes": {
            "C": """
#include <stdio.h>

int binarySearch(int arr[], int target,int low, int high){
    while(low <= high){
        int mid = (low + high)/2;
        if(arr[mid] == target) return mid;

        if(target > arr[mid]) low = mid + 1;
        else high = mid -1;
    }
    return -1;
}
int main()
{
    int arr[] = {6,8,10,13,45,67};
    int len = sizeof(arr)/ sizeof(int);
    int target = 90;
    int result = binarySearch(arr, target, 0, len-1);
    printf("%d", result);

    return 0;
}

""",
            "C++": """
No Code
""",
            "Java": """
No Code
"""
        }
    },

    
    

    
    
}

