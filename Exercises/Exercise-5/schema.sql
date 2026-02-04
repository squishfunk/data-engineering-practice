create table products (
    product_id bigserial primary key,
    product_code varchar(255) not null unique,
    product_description text
);

create table accounts (
    customer_id bigserial primary key, 
    first_name varchar(255) not null, 
    last_name varchar(255) not null, 
    address_1 varchar(255) not null, 
    address_2 varchar(255), 
    city varchar(255) not null, 
    "state" varchar(255) not null, 
    zip_code varchar(20) not null, 
    join_date date not null
);

create table transactions (
    transaction_id varchar(255) not null unique,
    transaction_date date not null, 
    product_id bigint not null references products(product_id), 
    quantity int not null default 1, 
    account_id bigint not null references accounts(customer_id)
);