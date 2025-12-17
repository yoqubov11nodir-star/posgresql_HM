# 1) select p.product_name, p.unit_price, p.category_id, os.order_date, count(o.order_id) as order_count from products p
# inner join order_details o on(o.product_id = p.product_id)
# inner join orders os on(os.order_id = o.order_id)
# where p.category_id = 1
# 	and p.unit_price > 10
# 	and to_char(order_date, 'YYYY') = '1996'
# group by p.product_name, p.unit_price, p.category_id, os.order_date
# order by os.order_date, p.product_name;
#
# 2) select s.company_name, p.unit_price, p.category_id, os.order_date from suppliers s
# inner join products p on(p.supplier_id = s.supplier_id)
# inner join order_details o on(o.product_id = p.product_id)
# inner join orders os on(os.order_id = o.order_id)
# where p.category_id = 3
# 	and p.unit_price = (
# 		select min(unit_price)
# 		from products
# 		where category_id = 3
# 	)
# 	and to_char(order_date, 'YYYY-MM') = '1997-07'
# order by os.order_date;

# 3) select c.contact_name, c.company_name, o.order_date , e.first_name, e.last_name from customers c
# inner join orders o on(o.customer_id = c.customer_id)
# inner join employees e on(e.employee_id = o.employee_id)
# where to_char(order_date, 'YYYY-MM') = '1998-03'

#4) select p.category_id, p.product_name, p.unit_price, os.order_date, sum(o.quantity) as total_sold from products p
# inner join order_details o on(o.product_id = p.product_id)
# inner join orders os on(os.order_id = o.order_id)
# where to_char(os.order_date, 'YYYY') = '1996'
# 	and p.unit_price = (
# 		select max(p2.unit_price)
# 		from products p2
# 		where p2.category_id = p.category_id
# 	)
# group by p.category_id, p.product_name, p.unit_price, os.order_date

#5) select c.company_name, c.contact_name, c.country, s.company_name, s.contact_name, s.country, o.order_date from customers c
# inner join orders o on(o.customer_id = c.customer_id)
# inner join order_details os on(os.order_id = o.order_id)
# inner join products p on(p.product_id = os.product_id)
# inner join suppliers s on(s.supplier_id = p.supplier_id)
# where to_char(o.order_date, 'YYYY') = '1997'
# 	and c.country = 'USA'
# 	and s.country = 'USA';

#6) select p.category_id, p.product_name, o.order_date, e.first_name, e.last_name from products p
# inner join order_details os on(os.product_id = p.product_id)
# inner join orders o on(o.order_id = os.order_id)
# inner join employees e on(e.employee_id = o.employee_id)
# where to_char(o.order_date, 'YYYY') = '1997'
# 	and p.category_id = 5;

#7) SELECT
#     c.city AS city_name,
#     TO_CHAR(o.order_date, 'MM') AS month,
#     COUNT(o.order_id) AS total_orders
# FROM customers c
# JOIN orders o ON o.customer_id = c.customer_id
# WHERE c.country = 'USA'
#   AND TO_CHAR(o.order_date, 'YYYY') = '1997'
# GROUP BY c.city, TO_CHAR(o.order_date, 'MM')
# ORDER BY c.city, month;
