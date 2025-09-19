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

    
}

