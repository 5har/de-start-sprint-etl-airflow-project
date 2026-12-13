CREATE TABLE raw.user_order_log (
	id int8 GENERATED ALWAYS AS IDENTITY( INCREMENT BY 1 MINVALUE 1 MAXVALUE 9223372036854775807 START 1 CACHE 1 NO CYCLE) NOT NULL,
	uniq_id varchar NULL,
	date_time timestamp NULL,
	city_id int4 NULL,
	city_name varchar NULL,
	customer_id int8 NULL,
	first_name varchar NULL,
	last_name varchar NULL,
	item_id int4 NULL,
	item_name varchar NULL,
	quantity int4 NULL,
	payment_amount numeric(14, 2) NULL,
	response text NULL,
	CONSTRAINT user_order_log_pkey PRIMARY KEY (id)
);

CREATE TABLE raw.user_activity_log (
	id int8 GENERATED ALWAYS AS IDENTITY( INCREMENT BY 1 MINVALUE 1 MAXVALUE 9223372036854775807 START 1 CACHE 1 NO CYCLE) NOT NULL,
	uniq_id varchar NULL,
	date_time timestamp NULL,
	action_id int4 NULL,
	customer_id int8 NULL,
	quantity int4 NULL,
	CONSTRAINT user_activity_log_pkey PRIMARY KEY (id)
);