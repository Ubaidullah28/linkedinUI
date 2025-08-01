from django.shortcuts import render


import psycopg

def get_connection():
    return psycopg.connect(
        user='postgres',
        password='axiom@0900',
        dbname='BusinessDevelopmentWarehouse',
        host='192.168.99.73',
        port='5432'
    )


def page1_view(request):
    if request.method == "POST":
        query = request.POST.get('query')
        location = request.POST.get('location')

        if query and location:
            combined = f"{query} in {location}"

            conn = get_connection()
            try:
                with conn.cursor() as cursor:
                    cursor.execute('INSERT INTO "public"."Job" ("Prompt") VALUES (%s)', [combined])
                conn.commit()
            finally:
                conn.close()

    return render(request, 'myapp/page1.html')